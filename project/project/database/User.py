from werkzeug.security import generate_password_hash, check_password_hash
from typing import List
from datetime import datetime


class User:
    def __init__(
        self,
        user_id: int,
        name: str,
        password: str,
        battalion: str,
        team_number: int,
        tasks_roles: List[str] | None = None,
        is_logged_in: bool = False
    ):
        self.id = user_id
        self.name = name
        self.password_hash = generate_password_hash(password)
        self.battalion = battalion
        self.team_number = team_number
        self.tasks_roles = tasks_roles or []
        self.is_logged_in = is_logged_in
        self.last_login_at = datetime.now()

    def login(self):
        self.is_logged_in = True
        self.last_login_at = datetime.now()

    def logout(self):
        self.is_logged_in = False

    def get_user_identifier(self) -> str:
        return generate_password_hash(self.password_hash + str(self.last_login_at.microsecond))

    def is_user_identifier(self, id) -> bool:
        return id == self.get_user_identifier()

    # -------- Password handling --------
    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

    # -------- Roles / Tasks --------
    def add_task_role(self, task_or_role: str):
        if task_or_role not in self.tasks_roles:
            self.tasks_roles.append(task_or_role)

    def remove_task_role(self, task_or_role: str):
        if task_or_role in self.tasks_roles:
            self.tasks_roles.remove(task_or_role)

    # -------- Permissions example --------
    def has_role(self, role: str) -> bool:
        return role in self.tasks_roles

    # -------- Serialization (useful for APIs / sessions) --------
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "battalion": self.battalion,
            "team_number": self.team_number,
            "tasks_roles": self.tasks_roles,
        }