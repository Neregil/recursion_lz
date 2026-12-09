def perev(n:int,m:int):
    l=str('')
    n1=int(n)
    while(n1>1): 
        if n1==1:n1=0
        p=int(n1%m)
        if p<10:l=l+str(int(p))
        elif p==10:l=l+'A'
        elif p==11:l=l+'B'
        elif p==12:l=l+'C'
        elif p==13:l=l+'D'
        elif p==14:l=l+'E'
        elif p==15:l=l+'F'
        n1=n1/m
    l=l[::-1]
    print(f"convert_to_base({n}, {m}) = {l}")
    if m<16:perev(n,m+1)

def main():
    n=input("Введите число: ")
    perev(n,2)

main()