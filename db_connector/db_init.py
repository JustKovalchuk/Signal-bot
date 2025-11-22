from tv_signals.models.currencies_model import CurrenciesModel
from tv_signals.models.analized_signals_model import AnalyzedSignalsTable
from tv_signals.models.signals_model import SignalsTable
from users.user import User
from users.manager_module import ManagerUser
from postback_api.models.account_model import Account
import json


def db_init(currencies_json_data):
    if isinstance(currencies_json_data, str):
        data = json.loads(currencies_json_data)
    else:
        data = currencies_json_data
    
    User.create_table()
    ManagerUser.create_table()

    Account.create_table()

    CurrenciesModel.create_table()
    CurrenciesModel.seed_currencies(data)

    AnalyzedSignalsTable.create_table()
    
    SignalsTable.create_table()