import configparser
import json

config = configparser.ConfigParser()
config.read("config.ini")

BOT_TOKEN = config["BOT"]["Token"]
SEARCH_ANALYZED_SIGNALS_DELAY = config["BOT"].getint("SearchAnalyzedSignalsDelay")

FOREX_DATA_TOKEN = config["MARKET"]["Token"]

MIN_TIMEZONE_HOURS = config["MARKET"].getint("MinTimeZoneHours", 10)
MAX_TIMEZONE_HOURS = config["MARKET"].getint("MaxTimeZoneHours", 23)
TRIAL_DAYS = config["MARKET"].getint("TrialDays", 1)

SIGNAL_SEARCH_DELAY = config["MESSAGES"].getint("SignalSearchDelay", fallback=60)
RESET_SEIS_WAIT_TIME = config["MESSAGES"].getint("ResetSeisWaitTime", fallback=600)

USERS_FOR_PRINT_COUNT = config["GENERAL"].getint("UsersForPrintCount", fallback=15)
SEND_MSG_DELAY = config["GENERAL"].getfloat("SendMsgDelay", fallback=0.1)
SEND_MSG_REPEAT_COUNT = config["GENERAL"].getint("SendMsgRepeatCount", fallback=50)
SEND_MSG_GROUP_COUNT = config["GENERAL"].getint("SendMsgGroupCount", fallback=20)

MINIMAL_DEPOSIT = config["GENERAL"].getint("MinimalDepositAmount")

MANAGER_USERNAME = config["ADMIN"]["ManagerUsername"]
TESTER_IDS = json.loads(config.get("ADMIN", "TesterIds"))
MANAGERS_IDS = json.loads(config.get("ADMIN", "ManagersIds"))
MANAGER_URL = f"https://t.me/{MANAGER_USERNAME[1:]}"
