'''for i in range(6,21,2):
    print(i,end=" ")

for i in range(19,4,-2):
    print(i,end=" ")


for i in range(6,23,2):
    print(i,end=" ")

    
for i in range(17,5,-2):
    print(i,end=" ")



a,b=map(int,input("Enter two numbers:").split(","))
if a<b:
    for i in range(a+1,b+1,2):
        if i%2==0:
            print(i,end=" ")
elif a>b:
    for i in range(a-1,b-1,-2):
        if i%2!=0:
            print(i,end=" ")'''



a,b=map(int,input("Enter two numbers:").split(","))
if a<b:
 i=a   
 while i<=b:
        if i%2==0:
            print(i,end=" ")
        i+=1    

elif a>b:
    i=a
    while i>b:
        if i%2!=0:
            print(i,end=" ")
        i-=1    



