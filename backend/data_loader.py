"""Data loading placeholder for real-time Ukraine air raid alerts.

This module defines ETL-oriented helpers to fetch source data, compute alert
metrics such as durations, and upsert normalized records into Supabase.
"""

from __future__ import annotations

import os
from datetime import datetime, timezone
from typing import Any, Dict, List

import requests
from requests import Response

from database import get_supabase_client


def fetch_alerts_from_source(timeout_seconds: int = 15) -> List[Dict[str, Any]]:
    """Fetch alert rows from the configured alerts API.

    Args:
        timeout_seconds: Request timeout in seconds.

    Raises:
        RuntimeError: If data cannot be fetched or parsed.

    Returns:
        A list of source alert dictionaries.
    """

    alerts_api_url: str = os.getenv("ALERTS_API_URL", "https://api.alerts.in.ua/v1/alerts")

    try:
        response: Response = requests.get(alerts_api_url, timeout=timeout_seconds)
        response.raise_for_status()
        payload: Any = response.json()
    except Exception as exc:
        raise RuntimeError(f"Unable to retrieve alerts from source API: {exc}") from exc

    if isinstance(payload, dict) and isinstance(payload.get("alerts"), list):
        return payload["alerts"]
    if isinstance(payload, list):
        return payload

    raise RuntimeError("Unexpected alerts API response format: expected list or {'alerts': [...]}.")


def compute_duration_minutes(start_time_iso: str, end_time_iso: str | None) -> float | None:
    """Compute alert duration in minutes from ISO timestamps.

    Args:
        start_time_iso: ISO-8601 alert start time.
        end_time_iso: ISO-8601 alert end time; current UTC is used when missing.

    Returns:
        Duration in minutes or None if timestamp parsing fails.
    """

    try:
        start_dt: datetime = datetime.fromisoformat(start_time_iso.replace("Z", "+00:00"))
        end_dt: datetime = (
            datetime.fromisoformat(end_time_iso.replace("Z", "+00:00"))
            if end_time_iso
            else datetime.now(tz=timezone.utc)
        )
        return round((end_dt - start_dt).total_seconds() / 60.0, 2)
    except Exception:
        return None


def transform_alert_record(raw_record: Dict[str, Any]) -> Dict[str, Any]:
    """Normalize source alert record into database-ready schema.

    Args:
        raw_record: Raw source row.

    Returns:
        Normalized alert dictionary for Supabase upsert.
    """

    start_time: str | None = raw_record.get("start_time")
    end_time: str | None = raw_record.get("end_time")

    return {
        "id": raw_record.get("id"),
        "start_time": start_time,
        "end_time": end_time,
        "duration": compute_duration_minutes(start_time or "", end_time) if start_time else None,
        "region": raw_record.get("region", "unknown"),
        "threat_type": raw_record.get("threat_type", "unknown"),
        "risk_level": raw_record.get("risk_level", "unclassified"),
    }


def upsert_alerts() -> int:
    """Fetch, normalize, and upsert alert data to Supabase.

    Raises:
        RuntimeError: If database upsert fails.

    Returns:
        Number of records attempted for upsert.
    """

    records: List[Dict[str, Any]] = [transform_alert_record(item) for item in fetch_alerts_from_source()]

    if not records:
        return 0

    try:
        supabase = get_supabase_client()
        supabase.table("alerts").upsert(records).execute()
        return len(records)
    except Exception as exc:
        raise RuntimeError(f"Supabase upsert failed: {exc}") from exc


if __name__ == "__main__":
    try:
        inserted_count: int = upsert_alerts()
        print(f"Upsert completed. Processed records: {inserted_count}")
    except Exception as run_error:
        print(f"Data loader execution failed: {run_error}")
