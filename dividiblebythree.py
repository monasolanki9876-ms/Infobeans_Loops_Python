a,b=map(int,input("Enter number:").split(","))
for i in range (a,b+1):
    if i%3==0:
        print(i,end=" ")





a,b=map(int,input("Enter number:").split(","))
i=a
while i<=b:
    if i%3==0:
        print(i,end=" ")
    i=i+1
        