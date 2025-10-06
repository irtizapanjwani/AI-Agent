from flask import Flask, request, jsonify
from flask_cors import CORS
import task_agent  # import your existing task_agent.py functions



app = Flask(__name__)
CORS(app)  # allow frontend to access API

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    user_input = data.get('message', '')
    try:
        response = task_agent.get_ai_reply(user_input)  # updated function
    except Exception as e:
        response = f"[ERROR] {e}"
    return jsonify({"reply": response})

if __name__ == '__main__':
    app.run(port=5000, debug=True)
