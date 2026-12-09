from user.models import User


class Repository:
    def __init__(self):
        self.__users_map = {}

    def add(self, new_user: User) -> None:
        if new_user.user_id in self.__users_map:
            raise ValueError("user_id 已存在")
        self.__users_map[new_user.user_id] = new_user

    def get_by_id(self, user_id: int) -> User | None:
        return self.__users_map.get(user_id, None)

    def get_all(self) -> list[User]:
        return list(self.__users_map.values())

    def delete(self, user_id: int) -> bool:
        if user_id not in self.__users_map:
            return False
        del self.__users_map[user_id]
        return True
