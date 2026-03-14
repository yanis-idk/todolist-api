from jose import jwt,JWTError
from datetime import datetime,timedelta
import s



def createtokken(data : dict):
    expired = datetime.utcnow() + timedelta(minutes=10)
    to_encode = data.copy()
    to_encode["exp"] = expired
    return jwt.encode(to_encode,s.secret_key,algorithm=s.algorithm)
def verifytokken(token : str):
    try:
        payload = jwt.decode(token, s.secret_key, algorithms=[s.algorithm])
        return payload
    except JWTError:
        return None

