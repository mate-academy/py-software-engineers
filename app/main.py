class SoftwareEngineer:
    skills = []


class BackendDeveloper(SoftwareEngineer):
    skills = ["Python", "SQL", "Django"]


class FrontendDeveloper(SoftwareEngineer):
    skills = ["JavaScript", "HTML", "CSS"]


class FullStackDeveloper(BackendDeveloper, FrontendDeveloper):
    skills = BackendDeveloper.skills + FrontendDeveloper.skills
