#13-m
class Course:
    def __init__(self, name, students):
        self.name = name
        self.__students = students

    def get_students(self):
        return self.__students

    def set_students(self, students):
        self.__students = students

c1 = Course("ali", 66)

print(c1.name)
print(c1.get_students())

c1.set_students(67)
print(c1.get_students())
