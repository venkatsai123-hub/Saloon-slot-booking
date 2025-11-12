import os

SECRET_KEY = os.environ.get('SECRET_KEY', 'your_secret_key')
SQLALCHEMY_DATABASE_URI = 'sqlite:///../instance/book_your_style.sqlite3'
SQLALCHEMY_TRACK_MODIFICATIONS = False

MAIL_SERVER = 'smtp.example.com'
MAIL_PORT = 587
MAIL_USE_TLS = True
MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
MAIL_DEFAULT_SENDER = os.environ.get('MAIL_DEFAULT_SENDER')