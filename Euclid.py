def Nod(n,m):
    ost=int(n)%int(m)
    if ost==0: return m
    else: return Nod(m,ost)

def main():
    n,m=input("Введите 2 числа через пробел: ").split()
    d=Nod(n,m)
    print(d)

main()