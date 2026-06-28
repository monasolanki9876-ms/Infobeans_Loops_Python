n=int(input("Enter number:"))
rev=0
for i in range(len(str(n))):
        rev=rev*10+n%10
        n=n//10    
print("Number is:",rev)   



n=int(input("Enter number:"))
rev=0
while n>0:
        rev=rev*10+n%10
        n=n//10 
print("Number is:",rev)   



