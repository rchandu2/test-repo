from datetime import datetime
import pytz
from zoneinfo import ZoneInfo


def print_current_datetime():
    timezone_1 = pytz.timezone("America/New_York")
    timezone_1_datetime = datetime.now(timezone_1)
    timezone_2 = pytz.timezone("Asia/Kolkata")
    timezone_2_datetime = datetime.now(timezone_2)
    et_formatted_datetime = timezone_1_datetime.strftime("%d-%m-%Y %H:%M:%S")
    ist_formatted_datetime = timezone_2_datetime.strftime("%d-%m-%Y %H:%M:%S")

    print(f"Date Time: {ist_formatted_datetime} {timezone_2}")
    print(f"Date Time: {et_formatted_datetime} {timezone_1}")


def timezone_difference(tz1: str, tz2: str):
    now_utc = datetime.now(ZoneInfo("UTC"))

    time_tz1 = now_utc.astimezone(ZoneInfo(tz1))
    time_tz2 = now_utc.astimezone(ZoneInfo(tz2))

    diff = time_tz2.utcoffset() - time_tz1.utcoffset()
    print(diff)


if __name__ == "__main__":
    print_current_datetime()
    timezone_difference("Asia/Kolkata", "America/New_York")