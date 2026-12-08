def fetch_user(user_id):
    print(f"Fetching user {user_id}")

    return {
        "id": user_id,
        "name": "Naveen"
    }


def get_user_name(user_id):
    user = fetch_user(user_id)
    return user["name"]
