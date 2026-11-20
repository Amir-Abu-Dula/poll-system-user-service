from typing import Any, Dict, List, Optional

from databases.interfaces import Record

from database import database
from model.user import User


def _to_user(record: Record) -> User:
    return User(
        id=record["id"],
        first_name=record["first_name"],
        last_name=record["last_name"],
        email=record["email"],
        age=record["age"],
        address=record["address"],
        joining_date=record["joining_date"],
        is_registered=record["is_registered"]
    )


async def create_user(user: User) -> int:
    query: str = """
    INSERT INTO `user` (first_name, last_name, email, age, address, joining_date)
    VALUES (:first_name, :last_name, :email, :age, :address, :joining_date)
    """
    values: Dict[str, Any] = {
        "first_name": user.first_name,
        "last_name": user.last_name,
        "email": user.email,
        "age": user.age,
        "address": user.address,
        "joining_date": user.joining_date
    }
    return await database.execute(query, values)


async def get_user_by_id(user_id: int) -> Optional[User]:
    query: str = """
    SELECT * FROM `user` WHERE id = :user_id
    """
    record: Optional[Record] = await database.fetch_one(query, {"user_id": user_id})
    return _to_user(record) if record else None


async def get_user_by_email(email: str) -> Optional[User]:
    query: str = """
    SELECT * FROM `user` WHERE email = :email
    """
    record: Optional[Record] = await database.fetch_one(query, {"email": email})
    return _to_user(record) if record else None


async def get_all_users() -> List[User]:
    query: str = """
    SELECT * FROM `user`
    """
    records: List[Record] = await database.fetch_all(query)
    return [_to_user(record) for record in records]


async def update_user(user_id: int, user: User) -> Optional[User]:
    query: str = """
    UPDATE `user`
    SET first_name = :first_name,
        last_name = :last_name,
        email = :email,
        age = :age,
        address = :address,
        joining_date = :joining_date
    WHERE id = :user_id
    """
    values: Dict[str, Any] = {
        "first_name": user.first_name,
        "last_name": user.last_name,
        "email": user.email,
        "age": user.age,
        "address": user.address,
        "joining_date": user.joining_date,
        "user_id": user_id
    }
    await database.execute(query, values)
    return await get_user_by_id(user_id)


async def delete_user_by_id(user_id: int) -> None:
    query: str = """
    DELETE FROM `user` WHERE id = :user_id
    """
    await database.execute(query, {"user_id": user_id})

async def register_user(user_id: int) -> Optional[User]:
    query: str = """
    UPDATE `user`
    SET is_registered = TRUE
    WHERE id = :user_id
    """
    await database.execute(query, {"user_id": user_id})
    return await get_user_by_id(user_id)