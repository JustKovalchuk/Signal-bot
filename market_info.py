from datetime import datetime

from utils.time import date_by_adding_business_days, now_time

import config


def get_trial_end_date():
    time_now = now_time()
    end_trial_date = date_by_adding_business_days(time_now, config.TRIAL_DAYS)
    end_trial_date = datetime.timestamp(end_trial_date)
    return end_trial_date


def is_trial_ended(trial_end_date):
    time_now = now_time()
    return datetime.timestamp(time_now) > trial_end_date


def is_market_working():
    time = now_time()
    return config.MIN_TIMEZONE_HOURS <= time.hour < config.MAX_TIMEZONE_HOURS and time.weekday() < 5
