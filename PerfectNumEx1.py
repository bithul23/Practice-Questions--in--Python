n=int(input("Enter your Number :"))
if(n<=0):
    print("{} is Invalid input".format(n))
else:
    perfect=0
    for i in range(1,n):
        if(n%i==0):
            print(i)
            perfect=perfect+i
if(perfect==n):
    print("{} sum is  {} perfect number ".format(n,perfect))
else:
    print("{} sum is  {} not perfect number".format(n,perfect))