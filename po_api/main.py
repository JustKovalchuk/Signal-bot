from flask import Flask
from po_api.po_callback import po_callback_bp

def flask_main():
    app = Flask(__name__)
    app.register_blueprint(po_callback_bp)
    app.run(port=5001, debug=True)