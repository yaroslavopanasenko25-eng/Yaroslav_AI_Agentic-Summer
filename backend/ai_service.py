"""Grok API service template for GuardianEye forecasting workflows.

This module prepares historical context windows and requests next-day risk
forecasts from Grok-compatible chat completion endpoints.
"""

from __future__ import annotations

import json
import os
from typing import Any, Dict, List

import requests
from requests import Response


class GrokForecastingService:
    """Service wrapper for Grok-based predictive risk inference."""

    def __init__(self) -> None:
        """Initialize service settings from environment variables."""

        self.api_key: str | None = os.getenv("GROK_API_KEY")
        self.api_url: str = os.getenv("GROK_API_URL", "https://api.x.ai/v1/chat/completions")
        self.model: str = os.getenv("GROK_MODEL", "grok-2-latest")

    def build_forecast_prompt(self, historical_rows: List[Dict[str, Any]]) -> str:
        """Build a structured forecasting prompt from historical records.

        Args:
            historical_rows: Alert/interception rows from the data layer.

        Returns:
            A clear instruction prompt for next-day risk prediction.
        """

        serialized_rows: str = json.dumps(historical_rows, ensure_ascii=False, indent=2)

        return (
            "You are a defense analytics forecaster. Analyze the historical Ukrainian air raid dataset "
            "and estimate next-day risk probabilities by region and threat type. "
            "Return JSON with keys: global_risk_probability, regional_risk_probabilities, "
            "expected_threats, confidence, rationale.\n\n"
            f"Historical dataset:\n{serialized_rows}"
        )

    def forecast_next_day_risk(self, historical_rows: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Request a next-day risk forecast from Grok.

        Args:
            historical_rows: Historical feature vectors for prompt context.

        Raises:
            RuntimeError: If API credentials are missing or request fails.

        Returns:
            Parsed response payload from Grok endpoint.
        """

        if not self.api_key:
            raise RuntimeError("GROK_API_KEY is required for forecasting requests.")

        prompt: str = self.build_forecast_prompt(historical_rows)
        headers: Dict[str, str] = {
            "Authorization": f"******",
            "Content-Type": "application/json",
        }
        payload: Dict[str, Any] = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": "You provide concise, structured defense forecasts."},
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.2,
        }

        try:
            response: Response = requests.post(self.api_url, headers=headers, json=payload, timeout=30)
            response.raise_for_status()
            return response.json()
        except Exception as exc:
            raise RuntimeError(f"Grok forecast request failed: {exc}") from exc
