numbers=(input("Enter a Three numbers: "))
a,b,c=numbers.split(",")
a=int(a)
b=int(b)
c=int(c)
if a>b and a>c:
    print("The largest number is:",a)
elif b>a and b>c:
    print("The largest number is:",b)
elif c>a and c>b:
    print("The largest number is:",c)
elif a==b and a==c:
    print("All numbers are equal")

