x=int(input("Enter the Limit::"))
a=0
b=1
print(a)
for i in range(x):
    print(b)
    t=b
    b=a+b
    a=t

