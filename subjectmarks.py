maths_m=int(input("Marks in Maths: "))
science_m=int(input("Marks in Science: "))
english_m=int(input("Marks in English: "))
total_marks=maths_m+science_m+english_m
average_total=float(total_marks)/3
grade=average_total>=80
grade1=average_total>=70 and average_total<80
grade2=average_total>=60 and average_total<70
grade3=average_total<60
print(f"Total Marks: {total_marks}")
print(f"Average: {average_total:.2f}")
if grade:
    print("Grade: A")
elif grade1:
    print("Grade: B")
elif grade2:
    print("Grade: C")
else:
    print("Grade: D")

