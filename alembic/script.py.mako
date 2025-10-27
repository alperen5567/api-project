"""${message}

Revision ID: ${up_revision}
Revises: ${down_revision | comma,n}
Create Date: ${create_date}
"""

from alembic import op
import sqlalchemy as sa


def upgrade() -> None:
% if upgrade_ops:
    ${format_ops(upgrade_ops)}
% else:
    pass
% endif


def downgrade() -> None:
% if downgrade_ops:
    ${format_ops(downgrade_ops)}
% else:
    pass
% endif
