# Input marks for three subjects
maths = float(input("Enter Mathematics marks: "))
python = float(input("Enter Python marks: "))
chemistry = float(input("Enter Chemistry marks: "))

# Calculate total marks
total = maths + python + chemistry

# Calculate average marks
average = total / 3

# Assign grade
if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

# Display the result
print("\nTotal Marks =", total)
print("Average Marks =", average)
print("Grade =", grade)
