n=int(input("Enter Your Number "))
if(n<=0):
    print("{} isinvalid input".format(n))
else:
    ds=0
    for d in str(n):
        ds=ds+int(d)
    print("{} is Sum is {}".format(n,ds))
print("*"*50)
sum=0
while(n>0):
    digit=n%10
    sum=sum+digit
    n=n//10
print("digit sum is{}".format(sum))