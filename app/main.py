class SoftwareEngineer:
    def __init__(self) -> None:
        self.skills = []


class BackendDeveloper(SoftwareEngineer):
    def __init__(self) -> None:
        super().__init__()
        self.skills.extend(["Python", "SQL", "Django"])


class FrontendDeveloper(SoftwareEngineer):
    def __init__(self) -> None:
        super().__init__()
        self.skills.extend(["JavaScript", "HTML", "CSS"])


class FullStackDeveloper(BackendDeveloper, FrontendDeveloper):
    def __init__(self) -> None:
        BackendDeveloper.__init__(self)
        self.skills.extend(["JavaScript", "HTML", "CSS"])
