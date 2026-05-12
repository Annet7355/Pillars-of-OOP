#Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f'Hi Iam {self.name}, I am {self.age} years old')

#child classes
class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade

    def study(self):
        print (f'{self.name} is studying')

class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def teach(self):
        print(f'{self.name} teaches {self.subject}')

s=Student('Annet', 21, '87')
t=Teacher('Mrs Annet',67,'maths')
s.introduce()
s.study()
t.teach()