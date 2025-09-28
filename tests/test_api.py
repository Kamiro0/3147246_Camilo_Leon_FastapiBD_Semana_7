import pytest, time
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_equipment_cache_speed():
    async with AsyncClient(app=app, base_url='http://test') as ac:
        r1 = await ac.get('/equipment')
        assert r1.status_code == 200
        t1 = time.time()
        r2 = await ac.get('/equipment')
        t2 = time.time()
        assert (t2 - t1) < 1.0
