class SoftwareEngineer:

    def __init__(self, name : str) -> None:
        self.name = name
        self.skills = []

    def learn_skill(self, skill : str) -> None:
        self.skills.append(skill)

class FrontendDeveloper(SoftwareEngineer):

    def __init__(self, name : str) -> None:
        super().__init__(name)
        if not "JavaScript" in self.skills:
            self.skills.append("JavaScript")
        if not "HTML" in self.skills:
            self.skills.append("HTML")
        if not "CSS" in self.skills:
            self.skills.append("CSS")

    def create_awesome_web_page(self) -> str:
        print(f"{self.name} is creating a webpage...")

        return "<h1>Hello world</h1>"

class BackendDeveloper(SoftwareEngineer):

    def __init__(self, name : str) -> None:
        super().__init__(name)
        if not "Python" in self.skills:
            self.skills.append("Python")
        if not "SQL" in self.skills:
            self.skills.append("SQL")
        if not "Django" in self.skills:
            self.skills.append("Django")

    def create_powerful_api(self) -> str:
        print(f"{self.name} is creating an API...")

        return "http://127.0.0.1:8000"

class AndroidDeveloper(SoftwareEngineer):

    def __init__(self, name : str) -> None:
        super().__init__(name)
        if not "Java" in self.skills:
            self.skills.append("Java")
        if not "Android studio" in self.skills:
            self.skills.append("Android studio")

    def create_smooth_mobile_app(self) -> str:
        print(f"{self.name} is creating a mobile app...")

        return "Ads every three swipes"

class FullStackDeveloper(BackendDeveloper, FrontendDeveloper, SoftwareEngineer):

    def __init__(self, name : str) -> None:
        super().__init__(name)

    def create_web_application(self) -> None:
        print(f"{self.name} started creating a web application...")

        self.create_powerful_api()
        self.create_awesome_web_page()