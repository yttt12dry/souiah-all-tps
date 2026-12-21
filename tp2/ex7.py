x=int(input("entre le nom du premier personne"))
y=int(input("entre l age du premier personne"))
a=int(input("entre le nom du deuxieme personne"))
b=int(input("entre l age du deuxieme personne"))
c=int(input("entre le nom du troisieme personne"))
d=int(input("entre l age du troisieme personne"))
if y>b and y>d:
    print(x,"est le plus age")
elif b>y and b>d:
    print(a,"est le plus age")
else:
    print(c,"est le plus age")    