#input a,b,c
a=int(input("Enter value of a:"))
b=int(input("Enter value of b:"))
c=int(input("Enter value of c:"))
root1=(-b+(b**2-4*a*c)**0.5)/(2*a)
root2=(-b-(b**2-4*a*c)**0.5)/(2*a)
print((f"Roots:{root1:.2f}, {root2:.2f}"))
#print("Roots:",(root1,root2),sep="")


