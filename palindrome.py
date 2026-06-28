n=int(input("Enter number:"))
temp=n
rev=0
for i in range(len(str(n))):
    rev=rev*10+n%10
    n=n//10
if rev==temp:
    print("Number is Palindrome")    
else:    
    print("Number is not Palindrome") 



n=int(input("Enter number:"))
temp=n
rev=0
while n>0:
    rev=rev*10+n%10
    n=n//10
if rev==temp:
    print("Number is Palindrome")    
else:    
    print("Number is not Palindrome") 

