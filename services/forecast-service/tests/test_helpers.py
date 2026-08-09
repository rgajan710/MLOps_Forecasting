import sys
from pathlib import Path

import pandas as pd
import pytest


sys.path.insert(0, str(Path(__file__).parents[1] / "app"))

from helpers import create_forecast_index


def test_create_forecast_index_returns_inclusive_daily_range():
    result = create_forecast_index(
        begin_date="2024-01-01T00:00:00Z", end_date="2024-01-03T00:00:00Z"
    )

    assert result["ds"].tolist() == list(
        pd.date_range("2024-01-01", "2024-01-03", freq="D")
    )


def test_create_forecast_index_defaults_to_seven_days_after_start():
    result = create_forecast_index(begin_date="2024-01-01T00:00:00Z")

    assert result["ds"].iloc[0] == pd.Timestamp("2024-01-01")
    assert result["ds"].iloc[-1] == pd.Timestamp("2024-01-08")
    assert len(result) == 8


def test_create_forecast_index_rejects_non_api_date_format():
    with pytest.raises(ValueError):
        create_forecast_index(begin_date="2024-01-01")