import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'this_is_a_secret_key'

    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://secureuser:StrongPassword123!@localhost/secure_login_db'

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    SESSION_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_HTTPONLY = True
