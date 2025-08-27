# データベースモデルの定義

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    work_duration = db.Column(db.Integer, nullable=False, default=25)
    break_duration = db.Column(db.Integer, nullable=False, default=5)

class Session(db.Model):
    __tablename__ = 'sessions'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    start_time = db.Column(db.DateTime, nullable=False)
    end_time = db.Column(db.DateTime, nullable=True)
    success = db.Column(db.Boolean, nullable=False, default=False)

    user = db.relationship('User', backref=db.backref('sessions', lazy=True))
