# test ai reviewer
def get_user(user_id: int):
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return query


##
