from user.service import Service

if __name__ == "__main__":
    # user = User("q", "小明", "xiao_m@example.com")
    service = Service()
    user1 = service.create_user("小明", "xiao_m@example.com")
    user2 = service.create_user("小明2", "xiao_m2@example.com")
    print(service.list_users())
    service.delete_user(user2.user_id)
    print(service.list_users())
    print(service.get_user(user1.user_id).email)
