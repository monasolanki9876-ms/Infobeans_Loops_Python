n=int(input("Enter number:"))
l=len(str(n))
temp=n
sum=0
count=0
for i in range(l):
    d=n%10
    sum=sum+d
    n=n//10
if temp%sum==0:
    print("Harshad no.")
else:
    print("Not Hrshad no.")                     

n=int(input("Enter number:"))
l=len(str(n))
temp=n
sum=0
count=0
while n>0:
    d=n%10
    sum=sum+d
    n=n//10
if temp%sum==0:
    print("Harshad no.")
else:
    print("Not Hrshad no.")                     
            