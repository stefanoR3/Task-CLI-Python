from typing import Optional
import sqlalchemy as sa
import sqlalchemy.orm as so
from app import db #takes db from the higer st

#sa: for types and query building (translation)
#so: support for using models

#the inheritance automatically triggers the metadata constructor,
#binding the database table to the current object

class User(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    username: so.Mapped[str] = so.mapped_column(sa.String(64), index=True, unique=True)
    password_hash: so.Mapped[Optional[str]] = so.mapped_column(sa.String(256))

class Tasks(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    description: so.Mapped[str] = so.mapped_column(sa.String(128), index=True, unique=True)
    status: so.Mapped[str] = so.mapped_column(sa.String(10), index=True)

#print function
def __repr__(self):
    return '<User> {}'.format(self.username)
