print("ax² + bx + c = 0.")
a = int(input("Entrer le coefficient a: "))
b = int(input("Entrer le coefficient b: "))
c = int(input("Entrer le coefficient c: "))
s=b**2 - 4*a*c
if s>0:
    x1=(-b+s**0.5)/(2*a)
    x2=(-b-s**0.5)/(2*a)
    print("l'équation a deux solutions réelles distinctes: x1=",x1,"et x2=",x2)
elif s==0:
    x=-b/(2*a)
    print("l'équation a une solution réelle double: x=",x)
else:
    print("l'équation n'a pas de solution réelle")
