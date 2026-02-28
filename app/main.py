from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app import models
from app.database import engine
from app.routers import user, post, auth, vote

# models.base.metadata.create_all(bind=engine)

app = FastAPI()
 
origins = ['*']

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# a path operation decoratore @ refrence the app . get/put/post/delete HTTP method (/ root path) if 
#               ('/login') the path operation will apply if the user goes to the url and did /login

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)

@app.get('/')
def root() : 
    return {'message':'Welcom to my API learning'}
