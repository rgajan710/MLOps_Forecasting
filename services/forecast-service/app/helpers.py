from pydantic import BaseModel
from typing import Optional
import datetime
import pandas as pd


DATE_FORMAT = "%Y-%m-%dT%H:%M:%SZ"


class ForecastRequest(BaseModel):
    store_id: str
    product_name: str
    begin_date: Optional[str] = None
    end_date: Optional[str] = None


def _parse_date(value: str) -> datetime.datetime:
    return datetime.datetime.strptime(value, DATE_FORMAT).replace(tzinfo=None)


def create_forecast_index(
    begin_date: Optional[str] = None, end_date: Optional[str] = None
) -> pd.DataFrame:
    """Create the inclusive daily date index expected by Prophet."""
    if begin_date is None:
        begin_date = datetime.datetime.now().replace(tzinfo=None)
    else:
        begin_date = _parse_date(begin_date)

    if end_date is None:
        end_date = begin_date + datetime.timedelta(days=7)
    else:
        end_date = _parse_date(end_date)

    forecast_index = pd.date_range(start=begin_date, end=end_date, freq="D")
    return pd.DataFrame({"ds": forecast_index})
