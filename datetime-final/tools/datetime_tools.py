from langchain.tools import tool
from datetime import datetime, date, timedelta


@tool
def get_current_datetime() -> str:
    """Get the current date and time.

    Args:
        None
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


@tool
def get_current_date() -> str:
    """Get today's date.

    Args:
        None
    """
    return date.today().strftime("%Y-%m-%d")


@tool
def get_day_of_week(date_str: str) -> str:
    """Get the day of the week for a given date.

    Args:
        date_str: The date in YYYY-MM-DD format
    """
    d = datetime.strptime(date_str, "%Y-%m-%d")
    return d.strftime("%A")


@tool
def days_between(date1: str, date2: str) -> int:
    """Get the number of days between two dates.

    Args:
        date1: First date in YYYY-MM-DD format
        date2: Second date in YYYY-MM-DD format
    """
    d1 = datetime.strptime(date1, "%Y-%m-%d")
    d2 = datetime.strptime(date2, "%Y-%m-%d")
    return abs((d2 - d1).days)

tools = [get_current_datetime, get_current_date, get_day_of_week, days_between]
tools_by_name = {tool.name: tool for tool in tools}
