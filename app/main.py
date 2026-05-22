
from fastapi import FastAPI
from . import models
from .database import engine
from .routers import post, user, auth, vote
from fastapi.middleware.cors import CORSMiddleware



# models.Base.metadata.create_all(bind=engine)
app = FastAPI()

#origins = ["https://www.google.com", 'https://www.youtube.com']
origins = ["http://localhost:8000"] # allow all domains.
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins, # Who can talk to me?
    allow_credentials=True, # can they send cookies/passwords?
    allow_methods=["*"], # what http actions can they do?
    allow_headers=["*"] # what extra metadata can they send?
)

 
app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)
# request Get method url: '/'
@app.get('/')
async def root():
    return {'message': 'welcome to my api'}






