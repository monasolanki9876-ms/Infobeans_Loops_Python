n=int(input("Enter number:"))
temp=n
sum=0
for i in range(n):
    s=n**2
    d=s%10
    sum=sum+d
    d=s//10
if temp==sum:
    print("Glowing Success!You've found the Neon Number.")   
else:
    print("Try again!Not quite glowing yet.")    




n=int(input("Enter number:"))
temp=n
sum=0
s=n**2
while n>0:
    d=s%10
    m=s//10
    sum=sum+d+m
if temp==sum:
    print("Glowing Success!You've found the Neon Number.")   
else:
    print("Try again!Not quite glowing yet.")    