from flask import Flask, request, jsonify
from flask_socketio import SocketIO, emit
from flask_cors import CORS

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS to allow connection from React client

# Initialize Socket.IO with Flask app
#socketio = SocketIO(app, cors_allowed_origins="http://localhost:5173")
#socketio = SocketIO(app, cors_allowed_origins="http://10.11.153.46:5173")
#socketio = SocketIO(app, cors_allowed_origins=["http://localhost:5173", "http://10.11.153.46:5173"])

socketio = SocketIO(app, cors_allowed_origins="*")
# Variable to store the latest message
latest_message = None

# Socket.IO connection handling
@socketio.on('connect')
def handle_connect():
    print("A user connected")
    emit('message', 'Welcome to the server!')

# Flask API endpoint to send data via Socket.IO (POST)
@app.route('/send', methods=['POST'])
def send_message():
    global latest_message
    # Get data from API request
    data = request.json.get('message', 'Default message')
    # Emit the data to all connected clients
    socketio.emit('message', data)
    print(f"Message sent via API: {data}")
    # Save the latest message
    latest_message = data
    return jsonify({"status": "success", "message": f"Message '{data}' sent"}), 200

# Flask API endpoint to get the latest message (GET)
@app.route('/get', methods=['GET'])
def get_latest_message():
    if latest_message:
        return jsonify({"status": "success", "message": latest_message}), 200
    else:
        return jsonify({"status": "error", "message": "No messages sent yet."}), 404

# Socket.IO disconnection handling
@socketio.on('disconnect')
def handle_disconnect():
    print("A user disconnected")

# Start the server
if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5001)
    #socketio.run(app, port=5001)
   # socketio.run(app, host='0.0.0.0', port=5001, threaded=True)

