import asyncio
from sqlalchemy import text
import pytest
import pytest_asyncio
from app.core.database import async_engine


@pytest.mark.asyncio
async def test_connection():
    async with async_engine.begin() as conn:
        result = await conn.execute(text("SELECT 1"))
        value = result.scalar()
        assert value == 1
        print(f"Connection successful, got {value}")
