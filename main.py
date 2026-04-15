from pyscript import display

# Class definition
class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return f"Hello! My name is {self.name}. I am from Section {self.section}, and my favorite subject is {self.favorite_subject}."

# Create 5 classmates
classmates = [
    Classmate("Kaitlyn", "Ruby", "Math"),
    Classmate("Aisha", "Ruby", "Science"),
    Classmate("Zipporah", "Ruby", "English"),
    Classmate("Jade", "Ruby", "Social Studies"),
    Classmate("Koby", "Ruby", "Homeroom")
]

# Show all introductions
display("=== Classmate Introductions ===")
for student in classmates:
    display(student.introduce())

# User input
name = input("Enter classmate name: ")
section = input("Enter section (Ruby, Sapphire, Topaz, Emerald): ")
favorite_subject = input("Enter favorite subject: ")

new_student = Classmate(name, section, favorite_subject)
classmates.append(new_student)

display("=== New Classmate Added ===")
display(new_student.introduce())