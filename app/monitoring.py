from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from starlette.responses import Response

REQUEST_COUNT = Counter(
    "flower_request_count",
    "Total HTTP requests",
    ["method", "endpoint"]
)

REQUEST_LATENCY = Histogram(
    "flower_request_latency_seconds",
    "Request latency seconds",
    ["endpoint"]
)

async def prom_middleware(request, call_next):
    REQUEST_COUNT.labels(method=request.method, endpoint=request.url.path).inc()
    with REQUEST_LATENCY.labels(endpoint=request.url.path).time():
        response = await call_next(request)

    response.headers["X-Process-Time"] = str(
        REQUEST_LATENCY.labels(endpoint=request.url.path)._sum.get()
    )
    return response

def metrics_response():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
