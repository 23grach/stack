def load(user):
    # load the user
    try:
        return db[user]
    except Exception:
        pass
