n=int(input("Enter Number:"))
l = len(str(n))    
for i in range(l):
 sq = n*n          
 l = len(str(n))     
if sq % (10**l)==n:
  print("Automorphic number")
else:
  print("Not Automorphic number")            


n=int(input("Enter Number:"))
i=1 
while i>n:
 sq = n*n          
 l = len(str(n))    
 i=i+1 
if sq % (10**l)==n:
  print("Automorphic number")
else:
  print("Not Automorphic number")            