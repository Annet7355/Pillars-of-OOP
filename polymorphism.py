from inheritance import Person


class Student(Person):
    def introduce(self):   #override person.introduce
        print(f'{self.name} is {self.age} years old')

class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):  #override person.introduce
        print(f'{self.name},Iam {self.age} , I teach {self.subject} ')



people =[
    Student("John", 25),
    Teacher("Mr.Peter", 87, 'Python'),
    Student('Annet', 34)
]
for person in people:
    person.introduce()  #calls the right introduce each time