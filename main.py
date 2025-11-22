def toplama(a,b):
    return a+b
def cixma(a,b):
    return a-b
def vurma(a,b):
    return a*b
def bolme(a,b):
    return a/b
a=input("First: ").strip()
b=input("Second: ").strip()
hesablama=input("Hesablama(+,-,*,/): ").strip()
try:
    a=float(a)
    b=float(b)
    if hesablama=="+":
        cvb=toplama(a,b)
    elif hesablama=="-":
        cvb=cixma(a,b)
    elif hesablama=="*":
        cvb=vurma(a,b)
    elif hesablama=="/":
        cvb=bolme(a,b)
    print("Cavab:",cvb,"\n")
except Exception:
    print("Diqqetli ol!")