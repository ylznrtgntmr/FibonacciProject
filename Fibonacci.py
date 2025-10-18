print("FIBONACCI SERIES")
n=int(input("n : "))
x=0
y=1
if n<=0:
    print("Invalid Transaction!")
elif n==1:
    print(x)
else:
    print(x,y, end=" ")
    for i in range(2,n):
        z = x + y
        print( z, end=" ")
        x , y = y , z



