from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import models
from database import engine
from routers.links import router as links_router
from routers.posts import router as posts_router

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Cross-origin requests from the Vite dev server and the production blog.
# Replace https://<your-blog-domain> when the blog URL is known.
# allow_credentials=False: public JSON API without browser cookies to the API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://blog-ivory-theta-76.vercel.app",
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(posts_router)
app.include_router(links_router)

@app.get("/")
def main():
    return {"message": "Hello World"}
