n=int(input("Enter number:"))
product=1
for i in range(1,n+1):
     if i%2!=0:
          product=product*i
     else:
          product=product
print("Product of Odd numbers:",product)               
          


n=int(input("Enter number:"))
product=1
i=1
while i<=n:
     if i%2!=0:
          product=product*i
     else:
          product=product
     i=i+1     
print("Product of Odd numbers:",product)                