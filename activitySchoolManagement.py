class Teacher(Person):
    def teach(self):
        print(f"{self.name} is teaching")

teacher1 = Teacher("Mona", 30)
print(f"Name: {teacher1.name}")
print(f"Age: {teacher1.get_age()} (note this age is privately accessed)")
teacher1.teach()
