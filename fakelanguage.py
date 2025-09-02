class FakeLanguage:
    def __init__(self, name: str, description: str, dict: dict[int, list[str]]):
        self.name = name
        self.description = description
        self.dictionary = dict
        