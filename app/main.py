from fastapi import FastAPI
from .routes import upload, runs, metrics
from .models.database import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI()



app.include_router(upload.router)
app.include_router(runs.router)
app.include_router(metrics.router)