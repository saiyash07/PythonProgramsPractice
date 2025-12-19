name= input("Enter student name: ")
rnumber= input("Enter roll number: ")
maths= float(input("Enter marks in Mathematics: "))
science= float(input("Enter marks in Science: "))
english= float(input("Enter marks in English: "))

print("\n--- Student Report Card ---")
print("Name: ", name)
print("Roll Number: ", rnumber)
total= maths + science + english
print("Total Marks: ", total)
avg= total / 3
print("Average Marks: ", avg)
if avg>=35:
    result = "Pass"
else:
    result = "Fail"

print("Result: ", result)