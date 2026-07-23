n=int(input("Enter your Number :"))
if(n<=0):
    print("{} is Invalid Input".format(n))
else:
    fact=1
    for i in range(n,0,-1):
        print(i)
        fact=fact*i
    print("Factorial of a Number ",fact)