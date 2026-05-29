from flask import Flask
from datetime import datetime
import socket
app = Flask(__name__)
@app.route('/')
def home():
    return f"""
    <h1>DevOps App running</h1>
    <h2>Hostname: {socket.gethostname()}</h2>
    <h3>Time: {datetime.now()}</h3>
    """
if __name__ == '__main__':
    app.run(host='0.0.0.0', port = 5000)