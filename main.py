from fastapi import FastAPI
from api.book import router as book_router
from api.students import router as student_router

app = FastAPI(
    title="Library Management API",
    description="API for Library Management System",
    version="1.0.0"
)

app.include_router(
    book_router
)
app.include_router(student_router)
