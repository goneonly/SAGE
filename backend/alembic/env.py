# 알렘빅 실행 설정 — DB 주소와 모델 목록을 알려줘 마이그레이션을 만들고 적용하게 한다

from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool

from alembic import context

# SAGE 설정 — DB 주소는 .env(settings)에서, 테이블 정의는 Base.metadata 에서 가져온다
from app.core.config import settings
from app.db.base import Base

# 모델을 import 해야 Base.metadata 에 테이블이 등록돼 autogenerate 가 비교할 수 있다(새 모델도 여기 추가)
from app.models.user import User  # noqa: F401
from app.models.article import Article  # noqa: F401
from app.models.term_cache import TermCache  # noqa: F401
from app.models.paraphrase_usage import ParaphraseUsage  # noqa: F401

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

config.set_main_option("sqlalchemy.url", settings.database_url)

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata  # autogenerate 가 DB 와 비교할 기준


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
