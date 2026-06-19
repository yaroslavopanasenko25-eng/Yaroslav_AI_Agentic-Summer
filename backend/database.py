"""Supabase database client setup for GuardianEye.

This module centralizes client initialization and enforces environment-based
configuration for secure credential handling.
"""

from __future__ import annotations

import os
from functools import lru_cache

from dotenv import load_dotenv
from supabase import Client, create_client


load_dotenv()


@lru_cache(maxsize=1)
def get_supabase_client() -> Client:
    """Create and cache a Supabase client instance.

    Raises:
        RuntimeError: If required environment variables are missing.

    Returns:
        Configured Supabase client.
    """

    supabase_url: str | None = os.getenv("SUPABASE_URL")
    supabase_key: str | None = os.getenv("SUPABASE_KEY")

    if not supabase_url or not supabase_key:
        raise RuntimeError("SUPABASE_URL and SUPABASE_KEY must be set in environment variables.")

    try:
        return create_client(supabase_url, supabase_key)
    except Exception as exc:  # pragma: no cover - SDK/network-level failure
        raise RuntimeError(f"Failed to initialize Supabase client: {exc}") from exc
