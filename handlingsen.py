#input:yes(or yes,Yes,Yes,YES)
#output:You have entered:Yes
choose=input("Enter Yes:")
choose=choose.strip().lower()
if choose=="yes":
    print("You have entered:Yes")
elif choose=="no":
    print("You have entered:No")
else:
    print("Invalid input")
    
 