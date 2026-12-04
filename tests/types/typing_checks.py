from collections.abc import AsyncIterator, Iterator
from typing import Any, assert_type

from sqlalchemy import Engine, ScalarResult
from sqlmodel import Session
from typeid import TypeID

from activemodel import BaseModel
from activemodel.mixins import TypeIDPrimaryKey
from activemodel.pytest.factories import ActiveModelFactory
from activemodel.query_wrapper import QueryWrapper
from activemodel.session_manager import (
    SessionManager,
    aglobal_session,
    get_engine,
    get_session,
    global_session,
    init,
)
from activemodel.utils import hash_function_code, raw_sql_exec


class User(BaseModel, table=True):
    id: TypeID = TypeIDPrimaryKey("usr")
    email: str


class UserFactory(ActiveModelFactory[User]):
    __model__ = User


def check_model_typing(user: User) -> None:
    assert_type(User.get(1), User | None)
    assert_type(User.one(1), User)
    assert_type(User.one_or_none(1), User | None)
    assert_type(User.first(), User | None)
    assert_type(User.sample(), User)
    assert_type(User.find_or_create_by(email="a@b.com"), User)
    assert_type(User.find_or_initialize_by(email="a@b.com"), User)
    assert_type(User.all(), Iterator[User])
    assert_type(list(User.all()), list[User])
    assert_type(user.save(), User)
    assert_type(user.refresh(), User)
    assert_type(user.delete(), bool)
    assert_type(user.json(), str)

    q = User.where(User.email == "a@b.com").order_by(User.id).no_autoflush()
    assert_type(q, QueryWrapper[User])
    assert_type(q.first(), User | None)
    assert_type(q.last(), User | None)
    assert_type(q.one(), User)
    assert_type(q.all(), Iterator[User])
    assert_type(list(q.all()), list[User])
    assert_type(q.count(), int)
    assert_type(q.exists(), bool)
    assert_type(q.scalar(), User | None)
    assert_type(q.exec(), ScalarResult[User])
    assert_type(q.delete(), None)
    assert_type(q.sql(), str)
    assert_type(q.sample(), User | None)
    assert_type(q.sample(2), list[User])

    assert_type(User.select(), QueryWrapper[User])
    assert_type(User.select().first(), User | None)
    assert_type(User.select(User.email), QueryWrapper[Any])
    assert_type(User.select(User.email).first(), Any | None)
    assert_type(User.select(User.email).scalar(), Any | None)


def check_session_manager_typing() -> None:
    manager = init("sqlite://")
    assert_type(manager, SessionManager)
    assert_type(get_engine(), Engine)
    assert_type(aglobal_session(), AsyncIterator[None])

    with get_session() as session:
        assert_type(session, Session)

    with manager.get_session() as manager_session:
        assert_type(manager_session, Session)

    with global_session() as shared_session:
        assert_type(shared_session, Session)


def check_factory_and_utils_typing() -> None:
    assert_type(UserFactory.save(), User)
    assert_type(UserFactory.foreign_key_typeid(), TypeID)
    assert_type(raw_sql_exec("SELECT 1"), None)
    assert_type(hash_function_code(check_model_typing), str)
