"""Time series analytics primitives for GuardianEye.

This module provides production-ready analytical boilerplate for frequency,
regional heat metrics, and seasonality decomposition.
"""

from __future__ import annotations

from typing import Any

import pandas as pd
from pandas import DataFrame, Series
from statsmodels.tsa.seasonal import DecomposeResult, seasonal_decompose


class TimeSeriesAnalytics:
    """Encapsulates reusable time series analysis routines."""

    @staticmethod
    def hourly_frequency_analysis(alerts_df: DataFrame) -> DataFrame:
        """Aggregate alert counts by hour of day.

        Args:
            alerts_df: DataFrame including a `start_time` column.

        Raises:
            ValueError: If required columns are missing.

        Returns:
            DataFrame with `hour` and `alert_count`.
        """

        if "start_time" not in alerts_df.columns:
            raise ValueError("Input DataFrame must include 'start_time'.")

        try:
            prepared_df: DataFrame = alerts_df.copy()
            prepared_df["start_time"] = pd.to_datetime(prepared_df["start_time"], utc=True, errors="coerce")
            prepared_df = prepared_df.dropna(subset=["start_time"])

            result_df: DataFrame = (
                prepared_df.assign(hour=prepared_df["start_time"].dt.hour)
                .groupby("hour", as_index=False)
                .size()
                .rename(columns={"size": "alert_count"})
                .sort_values(by="hour")
            )
            return result_df
        except Exception as exc:
            raise RuntimeError(f"Hourly frequency analysis failed: {exc}") from exc

    @staticmethod
    def regional_heat_calculation(alerts_df: DataFrame) -> DataFrame:
        """Compute region-level alert concentrations.

        Args:
            alerts_df: DataFrame including `region` values.

        Raises:
            ValueError: If required columns are missing.

        Returns:
            Region-ranked DataFrame containing alert counts.
        """

        if "region" not in alerts_df.columns:
            raise ValueError("Input DataFrame must include 'region'.")

        try:
            result_df: DataFrame = (
                alerts_df.fillna({"region": "unknown"})
                .groupby("region", as_index=False)
                .size()
                .rename(columns={"size": "alert_count"})
                .sort_values(by="alert_count", ascending=False)
            )
            return result_df
        except Exception as exc:
            raise RuntimeError(f"Regional heat calculation failed: {exc}") from exc

    @staticmethod
    def seasonality_decomposition(time_series: Series, period: int = 24) -> DecomposeResult:
        """Run additive seasonality decomposition for alert frequency signal.

        Args:
            time_series: Numeric indexed signal series.
            period: Seasonal cycle period.

        Raises:
            ValueError: If provided input cannot be decomposed.

        Returns:
            Statsmodels decomposition result object.
        """

        if time_series.empty:
            raise ValueError("Input time series must not be empty.")

        try:
            clean_series: Series = pd.to_numeric(time_series, errors="coerce").dropna()
            if clean_series.empty:
                raise ValueError("Time series must contain numeric values for decomposition.")
            return seasonal_decompose(clean_series, model="additive", period=period, extrapolate_trend="freq")
        except Exception as exc:
            raise ValueError(f"Seasonality decomposition failed: {exc}") from exc
