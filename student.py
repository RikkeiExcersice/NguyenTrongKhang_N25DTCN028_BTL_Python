from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, student_id, full_name):
        self.student_id = student_id
        self.full_name = full_name

    @abstractmethod
    def show_info(self):
        pass


class Student(Person):
    def __init__(self, student_id, full_name, class_name):
        super().__init__(student_id, full_name)
        self.class_name = class_name

    def show_info(self):
        print(
            f"{self.student_id} | "
            f"{self.full_name} | "
            f"{self.class_name}"
        )