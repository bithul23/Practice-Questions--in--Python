num=int(input("Enter your number: "))
if(num<0):
    print("{} is Invalid Input".format(num))
else:
    original=num
    rev=0
    while(num>0):
        digit=num%10
        rev=rev*10+digit
        num=num//10
print("Original Number :",original)
print("Reverse Number :",rev)


