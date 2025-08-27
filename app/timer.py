# タイマー管理用のエンドポイント

from flask import Flask, jsonify, request
from threading import Timer
from app.models import Session, db
from datetime import datetime

app = Flask(__name__)

timer = None
remaining_time = 0
is_running = False

def reset_timer():
    global timer, remaining_time, is_running
    if timer:
        timer.cancel()
    timer = None
    remaining_time = 0
    is_running = False

@app.route('/api/start', methods=['POST'])
def start_timer():
    global timer, remaining_time, is_running
    if is_running:
        return jsonify({"message": "Timer is already running."}), 400

    data = request.get_json()
    remaining_time = data.get("duration", 1500)  # デフォルトは25分

    def timer_done():
        global is_running
        is_running = False
        print("Timer finished!")

        # セッションを成功として保存
        session = Session(user_id=1, start_time=datetime.now(), end_time=datetime.now(), success=True)
        db.session.add(session)
        db.session.commit()

    timer = Timer(remaining_time, timer_done)
    timer.start()
    is_running = True

    # セッションを開始として保存
    session = Session(user_id=1, start_time=datetime.now(), success=False)
    db.session.add(session)
    db.session.commit()

    return jsonify({"message": "Timer started.", "duration": remaining_time})

@app.route('/api/stop', methods=['POST'])
def stop_timer():
    global timer, remaining_time, is_running
    if not is_running:
        return jsonify({"message": "No timer is running."}), 400

    timer.cancel()
    is_running = False
    return jsonify({"message": "Timer stopped.", "remaining_time": remaining_time})

@app.route('/api/reset', methods=['POST'])
def reset_timer_endpoint():
    reset_timer()
    return jsonify({"message": "Timer reset."})

if __name__ == '__main__':
    app.run(debug=True)
