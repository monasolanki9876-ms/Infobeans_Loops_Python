n=int(input("Enter number:"))
l=len(str(n))
smallest=9
for i in range(l):
    d=n%10
    if smallest<d:
        smallest=smallest
    else:    
        smallest=d    
    n=n//10
print("Smallest digit is:",smallest)        


n=int(input("Enter number:"))
l=len(str(n))
smallest=9
while n>0:
    d=n%10
    if smallest<d:
        smallest=smallest
    else:    
        smallest=d    
    n=n//10
print("Smallest digit is:",smallest)      