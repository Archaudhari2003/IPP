# Extra Practical: Write a Python program to create a student marksheet by
# accepting marks of five subjects, calculating total and percentage, and
# displaying grade using if-else.


s1 = int(input("Enter Subject 1 Marks: "))
s2 = int(input("Enter Subject 2 Marks: "))
s3 = int(input("Enter Subject 3 Marks: "))
s4 = int(input("Enter Subject 4 Marks: "))
s5 = int(input("Enter Subject 5 Marks: "))

total = s1 + s2 + s3 + s4 + s5
per = total / 5

print("Total Marks:", total)
print("Percentage:", per, "%")

if per >= 90:
    print("Grade: A+")
elif per >= 80:
    print("Grade: A")
elif per >= 70:
    print("Grade: B")
elif per >= 60:
    print("Grade: C")
elif per >= 35:
    print("Grade: D")
else:
    print("Fail")
