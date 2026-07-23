n=int(input("Enter a number :"))
if(n<=0):
    print("{} is Invalid Input".format(n))
else:
    org=n
    rev=0
    while(n>0):
        digit=n%10
        rev=rev*10+digit
        n=n//10
print("{} is original Number".format(org))
print("{} is rev number".format(rev))
if(org==rev):
        print("{} number is Palleondrome".format(org))
else:
    print("not pallendrome".format(org))
