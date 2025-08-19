Num = int(input("enter a number"))
print(f"Factors of {Num} are:")
i=1
while i<= Num:
    if Num % i == 0:
        print(i, end = " ")
    i+=1

     