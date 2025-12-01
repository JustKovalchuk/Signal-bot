Program consist of 2 subprograms:
    1. Bot (forex analyses + signals generation + tg bot)
    2. Flask webserver for postbacks (get user registration and deposits data from brokers)

Current realizetion runs them in one main.py file with multiprocessing. If you want to change that follow one of the instructions bellow.

Programs can be run separately. Check section is commented in main.py:
```
multiprocessing.Process(target=start_api).start() 
```
Ther you can run both scripts:
    1. Bot ```python main.py```
    2. Flask ```uvicorn postback_api.api_main:asgi_app --host 0.0.0.0 --port 5001 --reload```

Other way is start with bat file ```start.bat```. It will launch two separate terminals for each program.

Before RUN create config.ini in root folder with following content:
```
[GENERAL]
UsersForPrintCount = 15
SendMsgDelay = 0.1
SendMsgRepeatCount = 50
SendMsgGroupCount = 20

MinimalDepositAmount = 20

[BOT]
Token = __token__
Username = __username__ # optional
Password = __password__ # optional

[MESSAGES]
SignalSearchDelay = 60
ResetSeisWaitTime = 600

[MARKET]
Token = __token__
MinTimeZoneHours = 10
MaxTimeZoneHours = 23
TrialDays = 1

[ADMIN]
ManagerUsername = __username__
TesterIds = [__array_with_telegram_ids__]
ManagersIds = [__array_with_telegram_ids__]
```