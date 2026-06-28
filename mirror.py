n=int(input("Enter Transaction ID:"))
temp=n
l=len(str(n))
count=0
rev=0
for i in range(l):
    rev=rev*10+n%10
    n=n//10  
print("Reverse",rev)
d=abs(temp-rev)
print("Difference:",d)
for j in range(len(str(d))):
     tempe=d
     d%10
     count=count+1
     d//10
print("Count",count)
if tempe==0:
    print("Perfect Match")    
elif tempe%9==0:
    print("Verified")
else:
    print("Rejected")




n=int(input("Enter Transaction ID:"))
temp=n
l=len(str(n))
count=0
rev=0
while n>0:
    rev=rev*10+n%10
    n=n//10  
print("Reverse",rev)
d=abs(temp-rev)
print("Difference:",d)
for j in range(len(str(d))):
     tempe=d
     d%10
     count=count+1
     d//10
print("Count",count)
if tempe==0:
    print("Perfect Match")    
elif tempe%9==0:
    print("Verified")
else:
    print("Rejected")



