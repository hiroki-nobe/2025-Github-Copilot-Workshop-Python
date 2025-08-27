# 設定管理用のエンドポイント

from flask import Flask, request, jsonify
from app.models import User, db

app = Flask(__name__)

# Configure the database URI for SQLAlchemy
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'

# Initialize the database with the Flask app
db.init_app(app)

@app.route('/api/settings', methods=['GET', 'POST'])
def settings():
    if request.method == 'GET':
        user = User.query.first()  # 仮に最初のユーザーを取得
        if user:
            return jsonify({
                "work_duration": user.work_duration,
                "break_duration": user.break_duration
            })
        else:
            return jsonify({"message": "User not found."}), 404

    if request.method == 'POST':
        data = request.get_json()
        user = User.query.first()  # 仮に最初のユーザーを取得
        if not user:
            user = User(name="Default User")
            db.session.add(user)

        user.work_duration = data.get("work_duration", user.work_duration)
        user.break_duration = data.get("break_duration", user.break_duration)
        db.session.commit()

        return jsonify({"message": "Settings updated successfully!", "settings": {
            "work_duration": user.work_duration,
            "break_duration": user.break_duration
        }})

if __name__ == '__main__':
    app.run(debug=True)
