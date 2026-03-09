from datetime import timedelta

class Config:
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:MyNewPass123@localhost/daily_ease"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = "supersecretkey"
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(minutes=30)