a=int(input("Enter number:"))
b=int(input("Enter number:"))
if a<b:
    for i in range(a,b+1):
      print(i,end=">")
elif a>b:
   for i in range(a,b-1,-1):
    print(i,end=">")      

elif a==b:
    print("Already on the same floor")