from flask import Flask
from asgiref.wsgi import WsgiToAsgi
import postback_api.postback_callback as postback_callback

app = Flask(__name__)
app.register_blueprint(postback_callback.postback_callback_bp)
asgi_app = WsgiToAsgi(app)