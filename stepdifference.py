n=input("Enter number:")
l=len(str(n))
sum=0
largest=0
print("Step Differences:", end=" ")
for i in range(l-1):
    diff=abs((int(n[i]))-(int(n[i+1])))
    print(diff,end=" ")
    sum=sum+diff
    if diff>largest:
     largest=diff
print("\nSum",sum)        
print("Largest",largest)
if sum%l==0:
    print("Balanced number") 
else:
    print("Unbalanced number") 



    
       

n=input("Enter number:")
l=len(str(n))
sum=0
largest=0
print("Step Differences:", end=" ")
i=0
while i<l-1:
    diff=abs((int(n[i]))-(int(n[i+1])))
    print(diff,end=" ")
    sum=sum+diff
    if diff>largest:
     largest=diff
    i=i+1 
print("\nSum",sum)        
print("Largest",largest)
if sum%l==0:
    print("Balanced number") 
else:
    print("Unbalanced number")        