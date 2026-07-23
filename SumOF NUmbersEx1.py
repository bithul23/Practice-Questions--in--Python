n=int(input("Enter Your Numbers :"))
if(n<=0):
    print("{} is Invalid Input Try Again".format(n))
sum=0
i=1
while(i<=n):
    print(i)
    sum=sum+i
    i=i+1
print("sum of {} is {}".format(n,sum))
print("*"*50)
s=0
for i in range(1,n+1):
    print(i)
    s=s+i
print("sum of {} is {} ".format(n,s))
