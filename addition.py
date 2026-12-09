def Sloz(n:str,m:str,k:int,p:str,s1:int,s2:int,ost:int):
    if k==max(s1,s2)+1: return p[::-1]

    if k<=s1 and k<=s2:wr=int(n[s1-k])+int(m[s2-k])+ost
    elif k<=s1 and k>s2:wr=int(n[s1-k])+ost
    elif k<=s2 and k>s1:wr=int(m[s2-k])+ost

    if wr>9:ost=1
    else:ost=0

    wr=wr%10
    p=p+str(wr)
    return Sloz(n,m,k+1,p,s1,s2,ost)

def main():
    n,m=input("Введите два числа через пробел: ").split()
    s1=len(n)
    s2=len(m)
    d=Sloz(n,m,0,'',s1-1,s2-1,0)
    print(f"add_large_numbers({n},{m}) = {d}")

main()