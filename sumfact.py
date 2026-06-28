n=int(input("Enter number:"))
sum=0
count=0
for i in range(1,n+1):
       if n%i==0:
          count=count+1
          sum=sum+i
       else:
          count=count      
print("Sum of Factors:",sum)        



n=int(input("Enter number:"))
sum=0
count=0
i=1
while i<=n:
       if n%i==0:
          count=count+1
          sum=sum+i
       else:
          count=count 
       i=i+1       
print("Sum of Factors:",sum)         
