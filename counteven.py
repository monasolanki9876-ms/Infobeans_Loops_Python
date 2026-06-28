n=int(input("Enter number:"))
count=0
for i in range(len(str(n))):
    m=n%10
    if m%2==0:
        count=count+1
    n=n//10    
else:
        count=count    
print("count:",count)
    





n=int(input("Enter number:"))
count=0
while n>0:
    m=n%10
    if m%2==0:
        count=count+1
    n=n//10    
else:
        count=count    
print("count:",count)

