# VULNERABILITY_ID: SECRET_001
# Hardcoded Secret: Exposing sensitive credentials in source code.

class Config:
    SECRET_KEY = "super_secret_key_123!@#"
    DB_PASSWORD = "admin_password_do_not_share"
    AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE"
    AWS_SECRET_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

settings = Config()
