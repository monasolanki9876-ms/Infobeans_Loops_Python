n=int(input("Enter number:"))
l=len(str(n))
count=0
for i in range(l):
    m=n%10
    if m%2==0:
        count=count+1    
    n=n//10 
if count==l:
    print("All are Even") 
else:
    print("Not all are Even")  


n=int(input("Enter number:"))
l=len(str(n))
count=0
while n>0:
    m=n%10
    if m%2==0:
        count=count+1
    n=n//10 
if count==l:
    print("All are Even") 
else:
    print("Not all are Even")   


    
        