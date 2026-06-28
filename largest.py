n=int(input("Enter number:"))
l=len(str(n))
largest=0
for i in range(l):
    d=n%10
    if largest>d:
        largest=largest
    else:    
        largest=d    
    n=n//10
print("Largest digit is:",largest)        


n=int(input("Enter number:"))
l=len(str(n))
largest=0
while n>0 :
    d=n%10
    if largest>d:
        largest=largest
    else:    
        largest=d    
    n=n//10
print("Largest digit is:",largest)   