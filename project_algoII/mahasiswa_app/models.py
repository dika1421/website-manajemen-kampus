import re

class Person:
    def __init__(self, name):
        self.name = name

class Mahasiswa(Person):
    def __init__(self, nim, name, jurusan):
        super().__init__(name)
        self.nim = nim
        self.jurusan = jurusan

    def to_dict(self):
        return {"nim": self.nim, "name": self.name, "jurusan": self.jurusan}

    @staticmethod
    def validate(data):
        regex_nim = r"^\d{12}$"
        regex_name = r"^[A-Za-z ]+$"
        if not re.match(regex_nim, data.get("nim","")):
            raise ValueError("NIM must be 12 digits")
        if not re.match(regex_name, data.get("name","")):
            raise ValueError("Name must be letters only")
        return True
