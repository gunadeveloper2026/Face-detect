from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.employee import router as employee_router
from app.routes.attendance import router as attendance_router
from app.routes.camera import router as camera_router
from app.routes.dashboard import router as dashboard_router
from app.routes import idcard_detection
from app.routes.employee import router as employee_router
from app.routes import idcard_detection

app = FastAPI(title="Face Detection Attendance System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    dashboard_router,
    prefix="/dashboard",
    tags=["Dashboard"]
)

app.include_router(
    employee_router,
    prefix="/employees",
    tags=["Employees"]
)

app.include_router(
    attendance_router,
    prefix="/attendance",
    tags=["Attendance"]
)

app.include_router(
    camera_router,
    prefix="/camera",
    tags=["Camera"]
)
app.include_router(
    employee_router,
    prefix="/employees",
    tags=["Employees"]
)


app.include_router(
    idcard_detection.router,
    prefix="/api"
)

@app.get("/")
def home():
    return {
        "message": "Face Detection API Running"
    }