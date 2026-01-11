from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import (
    RunReportRequest,
    RunRealtimeReportRequest,
    DateRange,
    Dimension,
    Metric,
)

client = BetaAnalyticsDataClient()


def fetch_realtime_metrics(property_id: str):
    request = RunRealtimeReportRequest(
        property=f"properties/{property_id}",
        metrics=[
            Metric(name="activeUsers"),
            Metric(name="screenPageViews"),
        ],
        dimensions=[
            Dimension(name="country"),
            Dimension(name="pagePath"),
            Dimension(name="deviceCategory")

        ],
    )

    response = client.run_realtime_report(request)

    data = []
    for row in response.rows:
        data.append({
            "country": row.dimension_values[0].value,
            "activeUsers": row.metric_values[0].value,
            "pageViews": row.metric_values[1].value,
        })
    total_active_users = 0
    if response.totals:
        total_active_users = response.totals[0].metric_values[0].value

    return {
        "total_active_users": int(total_active_users),
        "by_country": data,
    }


def fetch_metrics(property_id: str, start_date: str, end_date: str):
    request = RunReportRequest(
        property=f"properties/{property_id}",
        date_ranges=[
            DateRange(start_date=start_date, end_date=end_date)
        ],
        metrics=[
            Metric(name="activeUsers"),
            Metric(name="sessions"),
            Metric(name="screenPageViews")
        ],
    )

    response = client.run_report(request)

    if not response.rows:
        return {
            "activeUsers": 0,
            "sessions": 0,
            "pageViews": 0
        }

    row = response.rows[0].metric_values

    return {
        "activeUsers": int(row[0].value),
        "sessions": int(row[1].value),
        "pageViews": int(row[2].value)
    }

