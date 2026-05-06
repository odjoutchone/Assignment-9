from classes import Person, Student, Graduate

# Create 5 Graduates

g1 = Graduate("Bill", "Zara", 2004, 5, 10, "Male", 3.25, 2024, True)
g2 = Graduate("Betty", "Tara", 1999, 8, 15, "Female", 2.25, 2023, False)
g3 = Graduate("Sydney", "Nye", 1995, 2, 20, "Female", 3.75, 2022, True)
g4 = Graduate("Jake", "Leedom", 1990, 11, 30, "Male", 2.75, 2021, False)
g5 = Graduate("Alex", "Jacobs", 2003, 1, 5, "Male", 3.55, 2024, True)

# Display results 

print("Total Students:", g1.total_students())
print("Average GPA:", g1.average_gpa())
print("Average Age:", g1.average_age())

print("Total Graduates With Job:", g1.total_with_job())
print("Total Graduates GPA > 3.0:", g1.total_high_gpa())
print("Average GPA of GPA > 3.0 group:", g1.average_high_gpa())