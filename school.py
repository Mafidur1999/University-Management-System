class Person:
    # Class variable to count the number of Person objects
    total_people = 0

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Person.total_people += 1

    def introduce(self):
        return f"Hi, I am {self.name}, {self.age} years old."
    
    @classmethod
    def get_total_people(cls):
        return cls.total_people

    
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
        self.course_list = []
        self.__gpa = 0.0  # Encapsulated private attribute for GPA
    
    def enroll_course(self, course):
        self.course_list.append(course)
    
    def show_courses(self):
        return f"Courses enrolled: {', '.join(self.course_list)}"
    
    # Getter and Setter for GPA with validation
    @property
    def gpa(self):
        return self.__gpa
    
    @gpa.setter
    def gpa(self, value):
        if 0 <= value <= 4.0:
            self.__gpa = value
        else:
            raise ValueError("GPA must be between 0 and 4.0")
    
    # Static method to check if student_id is valid
    @staticmethod
    def is_valid_id(student_id):
        return student_id.startswith("S-")
    
    def introduce(self):
        return f"Hi, I am {self.name}, a student with ID {self.student_id}, {self.age} years old."
    
    @classmethod
    def get_total_people(cls):
        return cls.total_people


class Teacher(Person):
    def __init__(self, name, age, employee_id, subject):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.subject = subject

    def introduce(self):
        return f"I am Professor {self.name}, teaching {self.subject}."
    

# Function to demonstrate polymorphism
def display_role(person):
    if isinstance(person, Student):
        return f"Student Role: {person.introduce()}"
    elif isinstance(person, Teacher):
        return f"Teacher Role: {person.introduce()}"
    else:
        return "Unknown Role"
    

# GraduateStudent class extending Student
class GraduateStudent(Student):
    def __init__(self, name, age, student_id, thesis_title):
        super().__init__(name, age, student_id)
        self.thesis_title = thesis_title
    
    def introduce(self):
        return f"Hi, I am {self.name}, a graduate student working on thesis: {self.thesis_title}, {self.age} years old."
    

# Example Usage:

# Creating Person objects
p1 = Person("John", 40)
p2 = Student("Alice", 21, "S-12345")
p3 = Teacher("Dr. Smith", 45, "T-987", "Computer Science")
p4 = GraduateStudent("Bob", 26, "S-54321", "AI Research")

# Demonstrating Encapsulation (GPA)
p2.gpa = 3.5  # Setting GPA through setter
print(f"{p2.name}'s GPA is {p2.gpa}")  # Getting GPA through getter

# Demonstrating polymorphism
print(display_role(p2))  # Should print Student Role
print(display_role(p3))  # Should print Teacher Role
print(display_role(p4))  # Should print Student Role for GraduateStudent

# Creating courses and enrolling
p2.enroll_course("Math 101")
p2.enroll_course("Physics 101")
print(p2.show_courses())  # Should print the courses the student is enrolled in

# Display total number of people created
print(f"Total people created: {Person.get_total_people()}")

# Checking valid student ID
print(f"Is {p2.student_id} a valid ID? {Student.is_valid_id(p2.student_id)}")
