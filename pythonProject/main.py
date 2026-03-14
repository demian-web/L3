class Student:
    amount = 0
    print("hello")
    def __init__(self, h=165, name = None):
        self.height = h
        self.name = name
        Student.amount = Student.amount + 1
    def __str__(self):
        return f"Student({self.name})"
    def __del__(self):
        print(f"{self.name}deleted")
    def grow(self, height=1):
        self.height += height


nick = Student(h=180,name="Nick")
print(nick)
kete = Student(h=176,name="Kete")
print(kete)
Max = Student()
print(f"Nick height={nick.height}cm.")
print(f"Kete height={kete.height}cm.")
print(f"Max height={Max.height}cm.")
Max.grow(10)
print(f"Max height={Max.height}cm.")
print(Student.amount)































































