users = []

def get_users():
    return users


def create_user(user_id: int, name: str, email: str):
    user = {
        "id": user_id,
        "name": name,
        "email": email
    }
    users.append(user)
    return user