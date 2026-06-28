a,b=map(int,input("Enter two numbers:").split(","))
for i in range(a,b+1):
     if i%5==0:
          a=i
          if a%2!=0:
               print(a,end=" ")
          else:
               a=a     


a,b=map(int,input("Enter two numbers:").split(","))
i=a
while i<b:
     if i%5==0:
          a=i
          if a%2!=0:
               print(a,end=" ")
          else:
               a=a  
     i=i+1     

