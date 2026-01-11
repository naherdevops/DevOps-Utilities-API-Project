from fastapi import APIRouter, HTTPException
from services.metries_service import get_system_metrics
router = APIRouter()


@router.get("/metrics", status_code=200)
def get_metrics():

    try:
        metries = get_system_metrics()
        return metries
    except:
        raise HTTPException(
        status_code=500,
        detail="Error retrieving system metrics"
    )