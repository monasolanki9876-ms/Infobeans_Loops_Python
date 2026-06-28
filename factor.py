n=int(input("Enter number:"))
count=0
for i in range(1,n+1):
       if n%i==0:
          count=count+1
       else:
          count=count      
print("Count of Factors:",count)          




n=int(input("Enter number:"))
count=0
i=1
while i<=n:
       if n%i==0:
          count=count+1
       else:
          count=count 
       i=i+1       
print("Count of Factors:",count)          