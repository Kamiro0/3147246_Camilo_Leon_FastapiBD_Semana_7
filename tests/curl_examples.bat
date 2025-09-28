@echo off
REM Levantar app: uvicorn app.main:app --reload --port 8000
echo GET /equipment (primera vez = cache miss)
curl -i http://localhost:8000/equipment
echo.
echo GET /equipment (segunda vez = cache hit)
curl -i http://localhost:8000/equipment
echo.
echo POST /reservations (crear reserva)
curl -i -X POST http://localhost:8000/reservations -H "Content-Type: application/json" -d "{\"client_name\":\"Camilo Test\",\"equipment_id\":1,\"quantity\":1,\"time_slot\":\"2025-10-01T10:00:00\"}"
echo.
echo GET /reservations
curl -i http://localhost:8000/reservations
