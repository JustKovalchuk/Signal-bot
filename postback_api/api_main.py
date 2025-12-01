
import uvicorn
from flask import Flask
from asgiref.wsgi import WsgiToAsgi
import postback_api.postback_callback as postback_callback
import sys

app = Flask(__name__)
app.register_blueprint(postback_callback.postback_callback_bp)
asgi_app = WsgiToAsgi(app)

def flask_main():
    asgi_app(host='0.0.0.0', port=5001)


def start_api():
    print("Starting Uvicorn API Server...")
    try:
        uvicorn.run(
            asgi_app,
            host="0.0.0.0",
            port=5001,
            reload=False, 
            log_level="info"
        )
    except Exception as e:
        print(f"ERROR: Failed to start API server: {e}", file=sys.stderr)
        