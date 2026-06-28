n=int(input("Enter number:"))
l=len(str(n))
for i in range(l-1):
    d=n%10
    n=n//10
print(n)    



n=int(input("Enter number:"))
temp=n
l=len(str(n))
while n>10:
    d=n%10
    n=n//10
print(n)    