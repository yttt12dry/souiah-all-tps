x=int(input("entre le premier nombre"))
y=int(input("entre le deuxieme nombre"))
a=int(input("entre le troisieme nombre"))
b=int(input("entre le quatrieme nombre"))
if x>y and x>a and x>b:
    print(x,"est le plus grand")
elif y>x and y>a and y>b:
    print(y,"est le plus grand")
elif a>x and a>y and a>b:
    print(a,"est le plus grand")
else:
    print(b,"est le plus grand")