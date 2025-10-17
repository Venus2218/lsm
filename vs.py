a=int(input("enter a number"))
for i in range(2,a//2 +1):
    if a%i==0:
        print("not prime")
print("prime")