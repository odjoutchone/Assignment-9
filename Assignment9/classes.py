from datetime import date

# Person Class
class Person(object):

    def __init__(self, firstname, lastname, year, month, day, gender):
        self.firstname = firstname
        self.lastname = lastname
        self.gender = gender

        # Store the DOB  
        self.dob = date(year, month, day)
        self.age = self.calculate_age()

    # Calculate Age from Date of Birth
    def calculate_age(self):
        today = date.today()
        age = today.year - self.dob.year
        if (today.month, today.day) < (self.dob.month, self.dob.day):
            age -= 1
        return age


# Student Class 
class Student(Person):

    stuStudentCount = 0
    stuGPATotal = 0
    stuAgeTotal = 0

    def __init__(self, firstname, lastname, year, month, day, gender, GPA):

        # Person constructor 
        Person.__init__(self, firstname, lastname, year, month, day, gender)

        self.GPA = GPA

        Student.stuStudentCount += 1
        Student.stuGPATotal += GPA
        Student.stuAgeTotal += self.age


    # Total Students
    def total_students(self):
        return Student.stuStudentCount


    # Average GPA
    def average_gpa(self):
        if Student.stuStudentCount == 0:
            return 0
        return Student.stuGPATotal / Student.stuStudentCount


    # Average Age
    def average_age(self):
        if Student.stuStudentCount == 0:
            return 0
        return Student.stuAgeTotal / Student.stuStudentCount


# Graduate Class 
class Graduate(Student):

    gradJobCount = 0
    gradHighGPAcount = 0
    gradHighGPATotal = 0

    def __init__(self, firstname, lastname, year, month, day, gender, GPA, gradYear, jobStatus):

        # Student constructor
        Student.__init__(self, firstname, lastname, year, month, day, gender, GPA)

        self.gradYear = gradYear
        self.jobStatus = jobStatus

        if jobStatus == True:
            Graduate.gradJobCount += 1

        if GPA > 3.0:
            Graduate.gradHighGPAcount += 1
            Graduate.gradHighGPATotal += GPA


    # Total with Job
    def total_with_job(self):
        return Graduate.gradJobCount


    # Total GPA > 3.0
    def total_high_gpa(self):
        return Graduate.gradHighGPAcount


    # Average GPA of GPA > 3.0 
    def average_high_gpa(self):
        if Graduate.gradHighGPAcount == 0:
            return 0
        return Graduate.gradHighGPATotal / Graduate.gradHighGPAcount