import os

exec(open("example.config.py", encoding="utf-8").read())

token = os.environ["BOT_TOKEN"]
secret_key = os.environ.get("SECRET_KEY", "najm-secret-2026")
