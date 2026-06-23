from datetime import date, datetime, timedelta


def today(fmt="%Y-%m-%d"):
    return date.today().strftime(fmt)


def offset_date(days=0, fmt="%Y-%m-%d"):
    return (datetime.now() + timedelta(days=days)).strftime(fmt)

