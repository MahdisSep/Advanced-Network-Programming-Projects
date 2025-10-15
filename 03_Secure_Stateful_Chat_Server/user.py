class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.history = []
        self.state = 'available'

    def __eq__(self, other):
        return self.username == other.username

    def __repr__(self):
        return f"User(username={self.username})"


