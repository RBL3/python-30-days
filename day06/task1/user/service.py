from user.models import User
from user.repository import Repository


class Service:
    def __init__(self):
        self.__repository = Repository()

    def create_user(self, username: str, email: str) -> User:
        users = self.__repository.get_all()

        id = max((user.user_id for user in users), default=0) + 1
        new_user = User(id, username, email)
        self.__repository.add(new_user)
        return new_user

    def get_user(self, user_id: int) -> User | None:
        return self.__repository.get_by_id(user_id)

    def list_users(self) -> list[User]:
        return self.__repository.get_all()

    def delete_user(self, user_id: int) -> bool:
        return self.__repository.delete(user_id)
