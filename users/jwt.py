import base64
from datetime import datetime, timezone, timedelta
import jwt
import os

sign_key = str(os.environ.get('JWT_SIGN_KEY'))

def generate_confirm_token(user_id):
    message = {
        'user_id': user_id,
        'exp': int((datetime.now(timezone.utc) + timedelta(hours=24)).timestamp()),
        'iat': int(datetime.now(timezone.utc).timestamp())
    }
    return jwt.encode(message, sign_key, algorithm='HS256')
