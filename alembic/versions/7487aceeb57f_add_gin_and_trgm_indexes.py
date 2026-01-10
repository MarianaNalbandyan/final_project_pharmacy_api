from alembic import op
import sqlalchemy as sa

revision = '7487aceeb57f' #id текущей миграции
down_revision = '36142ee41b37' #предыдущая миграция
branch_labels = None
depends_on = None


def upgrade():
    # GIN + pg_trgm индекс для поиска по названию лекарства
    op.execute("""
        CREATE INDEX idx_medicine_name_trgm
        ON medicine USING gin (name gin_trgm_ops)
    """)

    # GIN индекс для JSONB поля
    op.execute("""
        CREATE INDEX idx_medicine_extra_info_gin
        ON medicine USING gin (extra_info)
    """)


def downgrade():
    op.execute("DROP INDEX IF EXISTS idx_medicine_name_trgm")
    op.execute("DROP INDEX IF EXISTS idx_medicine_extra_info_gin")


#каждый файл в versions это одна миграция(пошаговое
#изменение структуры БД ) базы данных