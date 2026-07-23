word=input("enter a your Word :")
rev=""
for ch in word:
    rev=ch+rev
print("{} Orginal Word".format(word))
print("{} rev Word".format(rev))
if(word==rev):
    print("{} is Pallindrome".format(word))
else:
    print("{} is Not Pallindrome".format(word))