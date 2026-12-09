class User:
    def __init__(self, user_id: int, username: str, email: str):
        if isinstance(user_id, bool) or not isinstance(user_id, int):
            raise TypeError("user_id 必须是整数")

        if not username.strip():
            raise ValueError("username 不能为空")

        if "@" not in email:
            raise ValueError("email 必须包含 @")

        self.user_id = int(user_id)
        self.username = username
        self.email = email
