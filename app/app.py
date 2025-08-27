# アプリケーションのエントリーポイント

from flask import Flask
from app.models import db

app = Flask(__name__)

# データベース設定
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route('/')
def index():
    return "Hello, Pomodoro!"

if __name__ == '__main__':
    app.run(debug=True)
