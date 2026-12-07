import sys
from pathlib import Path

import pytest_asyncio

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from database.db import Database  # noqa: E402
from database.repository import Repository  # noqa: E402


@pytest_asyncio.fixture
async def repo(tmp_path):
    db = Database(str(tmp_path / "test.db"))
    await db.connect()
    await db.init_tables()
    yield Repository(db)
    await db.disconnect()
