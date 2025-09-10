<%
"""Migration script template for Alembic."""
from sqlalchemy import MetaData
from sqlalchemy import Table, Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship

# This is the metadata object that will be used to create the tables
metadata = MetaData()

# Define your tables here
# Example:
# users = Table(
#     'users', metadata,
#     Column('id', Integer, primary_key=True),
#     Column('username', String, unique=True, nullable=False),
#     Column('created_at', DateTime, nullable=False),
# )

# Add your migration logic here
# Example:
# def upgrade():
#     # commands to upgrade the database
#     pass

# def downgrade():
#     # commands to downgrade the database
#     pass
%>