n=int(input("Enter Number:"))
l=len(str(n))
sum=0
temp=n
for i in range(l):
         d=n%10
         c=d**l
         sum=sum+c
         n=n//10
if sum==temp:
        print("Armstrong number")
else:
        print("Not Armstrong number")      



n=int(input("Enter Number:"))
l=len(str(n))
sum=0
temp=n
while n>0:
         d=n%10
         c=d**l
         sum=sum+c
         n=n//10
if sum==temp:
        print("Armstrong number")
else:
        print("Not Armstrong number") 