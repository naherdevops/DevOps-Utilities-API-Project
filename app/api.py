from fastapi import FastAPI # Importing FastAPI class
from routers import metrics, aws  # Importing the metrics router


app = FastAPI( # Creating an instance of FastAPI
    title="Internal DevOps Utilities API",  # Setting the title of the API
    description="This is an Internal API Utilities App for Monitoring metrics. AWS Usages, Log Analysis, etc",  # Setting the description of the API
    version="1.1.0",  # Setting the version of the API
    doc_url="/docs",  # Setting the documentation URL
    redoc_url="/redoc"  # Setting the ReDoc URL

)

@app.get("/")  # Defining a GET endpoint at the root URL
def hello():
    """
    This is a Hello API, just for testing, if the API is working fine.

    """
    return {"message": "Hello, DevOps Utilities API is working fine!"}

app.include_router(metrics.router)  # Including the metrics router in the main app
app.include_router(aws.router, prefix="/aws")  # Including the AWS router in the main app
