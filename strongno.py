n=int(input("Enter Number:"))
temp=n
count=0
l=len(str(n))
for i in range(l):
    d=n%10
    n=n//10
    fact=1
    for j in range(1,d+1):
      fact=fact*j
    count=count+fact
if temp==count:
   print("Strong number")
else:
   print("Not strong number")         


n=int(input("Enter Number:"))
temp=n
count=0
l=len(str(n))
while n>0:
    d=n%10
    n=n//10
    fact=1
    for j in range(1,d+1):
      fact=fact*j
    count=count+fact
if temp==count:
   print("Strong number")
else:
   print("Not strong number")         

 