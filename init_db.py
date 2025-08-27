# データベースの初期化スクリプト

from app.app import app, db

# アプリケーションコンテキストを使用してデータベースを初期化
with app.app_context():
    db.create_all()
    print("データベースが初期化されました！")
