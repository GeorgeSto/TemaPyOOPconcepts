from fastapi import FastAPI
from app.controllers import controller
from app.database import init_db
from app.controllers.controller import router
from app.controllers.controller import auth_router
from app.controllers.monitoring_controller import monitoring_router

app = FastAPI()

@app.on_event("startup")
def startup():
    init_db()

app.include_router(controller.router)
app.include_router(auth_router)
app.include_router(monitoring_router)