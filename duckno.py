n=int(input("Enter number:"))
l=len(str(n))
x=0
for i in range(l):
    d=n%10
    n=n//10
    if d==0:
        x=1
if x==1:        
    print("Duck number")
else:
    print("Not Duck number")
    


n=int(input("Enter number:"))
l=len(str(n))
x=0
while n>0:
    d=n%10
    n=n//10
    if d==0:
        x=1
if x==1:        
    print("Duck number")
else:
    print("Not Duck number")
    