from fastapi import FastAPI

# Create the FastAPI application
app = FastAPI(
    title="Job Application Tracker API",
    description="An API to manage and track job applications.",
    version="1.0.0"
)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Job Application Tracker API",
        "status": "running"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }