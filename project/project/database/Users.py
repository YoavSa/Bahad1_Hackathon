from database.User import User

class Users:
    def __init__(self):
        self.user_list = []
        self.battalions = {"אלון": {"סהר": ['1', '2', '3']}}

    def add_user(self, name, password, user_id, battalion, team):
        new_user = User(name=name, password=password, user_id=user_id, battalion=battalion, team_number=team)
        self.user_list.append(new_user)
        return new_user

    def get_user(self, url_identifier):
        for user in self.user_list:
            if user.is_user_identifier(url_identifier):
                return user
        return None

    def get_users_by(self, func):
        return [user for user in self.user_list if func(user)]
