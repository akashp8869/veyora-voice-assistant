from functools import lru_cache
from psycopg_pool import ConnectionPool
from langgraph.checkpoint.postgres import PostgresSaver
import config


@lru_cache(maxsize=1)
def get_checkpointer():
    """Shared PostgreSQL checkpointer with connection health checks."""

    pool = ConnectionPool(
        conninfo=config.POSTGRES_URL,
        min_size=1,
        max_size=5,
        kwargs={
            "autocommit": True,
            "prepare_threshold": 0,
        },
        check=ConnectionPool.check_connection,
        open=True,
    )

    pool.wait()

    saver = PostgresSaver(pool)
    saver.setup()

    return saver
