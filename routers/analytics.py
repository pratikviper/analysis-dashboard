from fastapi import APIRouter
from datetime import date

from ga_client import fetch_metrics, fetch_realtime_metrics
from config import GA_PROPERTIES

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/daily")
def daily_metrics():
    result = {}
    for site, property_id in GA_PROPERTIES.items():
        result[site] = fetch_metrics(property_id, "today", "today")
    return {"range": "today", "data": result}


@router.get("/monthly")
def monthly_metrics():
    today = date.today()
    start_of_month = today.replace(day=1).isoformat()

    result = {}
    for site, property_id in GA_PROPERTIES.items():
        result[site] = fetch_metrics(property_id, start_of_month, "today")

    return {"range": "this_month", "data": result}


@router.get("/all-time")
def all_time_metrics():
    result = {}
    for site, property_id in GA_PROPERTIES.items():
        result[site] = fetch_metrics(property_id, "2000-01-01", "today")

    return {"range": "all_time", "data": result}


@router.get("/realtime")
def realtime_metrics():
    result = {}

    for site, property_id in GA_PROPERTIES.items():
        result[site] = fetch_realtime_metrics(property_id)

    return {"range": "realtime", "data": result}
