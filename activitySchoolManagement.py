class Principal(Person):
    def manage_school(self):
        print(f"{self.name} is managing the school")

    def role(self):
        print(f"{self.name} is the principal")

principal1 = Principal("Mr. X", 55)
print(f"Name: {principal1.name}")
print(f"Age: {principal1.get_age()}")
principal1.manage_school()
principal1.role()
