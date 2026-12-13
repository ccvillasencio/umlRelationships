class GuidanceCounselor(Person):
    def assist_students(self):
        print(f"{self.name} is assisting students")

    def role(self):
        print(f"{self.name} is a guidance counselor")

counselor1 = GuidanceCounselor("Ms. Cruz", 35)
print(f"Name: {counselor1.name}")
print(f"Age: {counselor1.get_age()}")
counselor1.assist_students()
counselor1.role()
