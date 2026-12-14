from functools import lru_cache
from psycopg_pool import ConnectionPool
from langgraph.checkpoint.postgres import PostgresSaver
import config


@lru_cache(maxsize=1)
def get_checkpointer():
    """Single shared PostgresSaver backed by a ConnectionPool.

    - Creates tables on first call (checkpoints, checkpoint_writes, checkpoint_blobs).
    - Pool is kept alive by lru_cache for the process lifetime.
    - autocommit + prepare_threshold=0 is the documented setup for langgraph postgres.
    """
    pool = ConnectionPool(
        conninfo=config.POSTGRES_URL,
        max_size=10,
        kwargs={"autocommit": True, "prepare_threshold": 0},
        open=True,
    )
    saver = PostgresSaver(pool)
    saver.setup()
    return saver
