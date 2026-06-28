n=int(input("Enter number:"))
x=0
if n<=1:
    print("Not Prime")
else:    
  for i in range(2,n):
    if n%i==0:
       x=1
       break
  if x==0:
    print("Prime number")
  else:
    print("Not Prime number")       


    
n=int(input("Enter number:"))
x=0
if n<=1:
    print("Not Prime")
else:   
  i=2 
  while i<n:
    if n%i==0:
       x=1
       break
    i=i+1
  if x==0:
    print("Prime number")
  else:
    print("Not Prime number")      