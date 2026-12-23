x=int(input("entre le nombre"))
s=x/2
a=0
for i in range(1,int(s)+1):
    a=a+i
if a==x:
    print("le nombre est parfait")
else:
    print("le nombre n est pas parfait")