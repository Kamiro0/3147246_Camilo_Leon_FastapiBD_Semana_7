import os
import time
from collections import defaultdict
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse

# Configuración de rate limit (en variables de entorno opcionales)
RATE_LIMIT_MAX = int(os.getenv("RATE_LIMIT_MAX", "10"))
RATE_LIMIT_WINDOW = int(os.getenv("RATE_LIMIT_WINDOW", "60"))

# Almacén en memoria: { (ip, ventana): [conteo, expiración] }
request_buckets = defaultdict(lambda: [0, 0])

class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, max_requests=RATE_LIMIT_MAX, window_seconds=RATE_LIMIT_WINDOW):
        super().__init__(app)
        self.max_requests = max_requests
        self.window_seconds = window_seconds

    async def dispatch(self, request: Request, call_next):
        identifier = request.client.host or "anon"
        bucket = int(time.time() // self.window_seconds)
        key = (identifier, bucket)

        count, expires_at = request_buckets[key]

        # Si ya expiró la ventana, reiniciar
        if expires_at < time.time():
            count = 0
            expires_at = time.time() + self.window_seconds

        # Incrementar
        count += 1
        request_buckets[key] = [count, expires_at]

        # Validar límite
        if count > self.max_requests:
            return JSONResponse(
                status_code=429,
                content={"detail": "Rate limit exceeded. Try again later."}
            )

        return await call_next(request)
