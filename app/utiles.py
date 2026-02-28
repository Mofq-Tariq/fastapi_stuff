from passlib.context import CryptContext

# pwd_context = CryptContext(schemes=['bcrypt'], deprecated='auto')
# use argon2 instead of bcrypt
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

def hash(password: str):
    return pwd_context.hash(password)

def verify(plain_password : str, hashed_password : str) :
    return pwd_context.verify(plain_password, hashed_password)
