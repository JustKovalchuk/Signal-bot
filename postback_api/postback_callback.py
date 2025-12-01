from flask import Flask, Blueprint, request, jsonify

import config

from utils.bot_utils import accept_registration_postback, accept_deposit_postback
from postback_api.models.account_model import Account
from users.user import User
from menu_text import BrokerName

postback_callback_bp = Blueprint("postback_callback", __name__)

# PocketOption

@postback_callback_bp.route('/po_callback', methods=['GET'])
async def get_po_data():
    args = None
    try:
        args = request.args.to_dict()

        trader_id = int(args.get('trader_id'))
        is_registration = args.get('reg').lower() == 'true'
        is_deposit = args.get('ftd', 'false').lower() == 'true' or args.get('dep', 'false').lower() == 'true'
        total_deposit = float(args.get('totaldep', 0) or 0)

        users: list[User] = User.get_users_with_account_id(trader_id)
        event_type = "registration" if is_registration else ("deposit" if is_deposit else "unknown")
        print(f"Webhook: {event_type}, trader_id: {trader_id}, total_deposit: {total_deposit}")

        account = Account(trader_id, BrokerName.POCKET_OPTION.value)
        account.create_if_not_exists()

        account = Account.get_by_id(account.id)

        if is_registration and not account.is_registered:
            Account.set_registration(trader_id)
            for u in users:
                await accept_registration_postback(u)
                print(f"\t\t accept_registration_po: {u.id}")
        if is_deposit and total_deposit > config.MINIMAL_DEPOSIT and not account.is_deposited:
            Account.set_deposit(trader_id)
            for u in users:
                await accept_deposit_postback(u)
                print(f"\t\t accept_deposit_po: {u.id}")

        return jsonify({"result": "ok"})
    except Exception as e:
        print("PO_CALLBACK_ERROR:", e, args)
        return jsonify({"result": "error"}), 500


@postback_callback_bp.route('/po_callback', methods=['POST'])
def post_po_data():
    answer = "Received POST request. Send GET request to handle webhooks!"
    print(answer)
    return jsonify({"result": answer})



# OlympTrade (Kingfin)

@postback_callback_bp.route('/ot_register_callback', methods=['GET'])
async def get_ot_register_data():
    args = None
    try:
        args = request.args.to_dict()

        trader_id = int(args.get('trader_id'))

        users: list[User] = User.get_users_with_account_id(trader_id)
        print(f"Webhook OlympTrade (Kingfin): registration, trader_id: {trader_id}")

        account = Account(trader_id, BrokerName.OLYMP_TRADE.value)
        account.create_if_not_exists()

        account = Account.get_by_id(account.id)

        if account.is_registered:
            return jsonify({"result": "ok"})
        
        Account.set_registration(trader_id)
        for u in users:
            await accept_registration_postback(u)
            print(f"\t\t accept_registration_ot: {u.id}")

        return jsonify({"result": "ok"})
    except Exception as e:
        print("OT_CALLBACK_ERROR:", e, args)
        return jsonify({"result": "error"}), 500


@postback_callback_bp.route('/ot_deposit_callback', methods=['GET'])
async def get_ot_deposit_data():
    args = None
    try:
        args = request.args.to_dict()

        trader_id = int(args.get('trader_id'))
        current_deposit = float(args.get('amount', 0) or 0)

        users: list[User] = User.get_users_with_account_id(trader_id)
        print(f"Webhook OlympTrade (Kingfin): deposit, trader_id: {trader_id}, current_deposit: {current_deposit}")

        account = Account(trader_id, BrokerName.OLYMP_TRADE.value)
        account.create_if_not_exists()

        account = Account.get_by_id(account.id)

        if account.is_deposited:
            return jsonify({"result": "ok"})
        
        # any deposit amount is accepted
        # if current_deposit > config.MINIMAL_DEPOSIT:
        Account.set_deposit(trader_id)
        for u in users:
            await accept_deposit_postback(u)
            print(f"\t\t accept_deposit_ot: {u.id}")

        return jsonify({"result": "ok"})
    except Exception as e:
        print("OT_CALLBACK_ERROR:", e, args)
        return jsonify({"result": "error"}), 500


@postback_callback_bp.route('/ot_first_deposit_callback', methods=['GET'])
async def get_ot_first_deposit_data():
    args = None
    try:
        args = request.args.to_dict()

        trader_id = int(args.get('trader_id'))
        current_deposit = float(args.get('amount', 0) or 0)

        users: list[User] = User.get_users_with_account_id(trader_id)
        print(f"Webhook OlympTrade (Kingfin): first_deposit, trader_id: {trader_id}, current_deposit: {current_deposit}")

        account = Account(trader_id, BrokerName.OLYMP_TRADE.value)
        account.create_if_not_exists()

        account = Account.get_by_id(account.id)

        if account.is_deposited:
            return jsonify({"result": "ok"})
        
        # any deposit amount is accepted
        # if current_deposit > config.MINIMAL_DEPOSIT:
        Account.set_deposit(trader_id)
        for u in users:
            await accept_deposit_postback(u)
            print(f"\t\t accept_deposit_ot: {u.id}")

        return jsonify({"result": "ok"})
    except Exception as e:
        print("OT_CALLBACK_ERROR:", e, args)
        return jsonify({"result": "error"}), 500