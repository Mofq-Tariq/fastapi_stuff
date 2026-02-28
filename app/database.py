from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from .config import settings

SQLALCHEMY_DATABASE_URL = f'postgresql://{settings.database_username}:{settings.database_password}@\
{settings.database_hostname}:{settings.database_port}/{settings.database_name}'

engine = create_engine(SQLALCHEMY_DATABASE_URL)

Sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

base = declarative_base()

# Dependency
def get_db() :
    db=Sessionlocal()
    try :
        yield db
    finally :
        db.close()

# while True : # try the code segment untill it connect to the database
#     try : 
#         conn=psycopg2.connect(host='localhost',database='my_FASTAPI',user='postgres',
#                           password='MOFQ2468mofq',cursor_factory=RealDictCursor)
#         cursor=conn.cursor()
#         print("The connection was succesfull")
#         break
#     except Exception as err :
#         print("some error has occured : ")
#         print(err)
#         time.sleep(2)