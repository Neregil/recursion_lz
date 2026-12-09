def VsegoDel(n,m,p):
    if m==n+1: return p
    if(n%m==0):return VsegoDel(n,m+1,p+n/m)
    else:return VsegoDel(n,m+1,p)
def main():
    n=int(input("Введите число: "))
    d=VsegoDel(n,2,0)
    #print(d)
    if d==n:l="True"
    else:l="False"
    print(f"is_perfect_number({n}) = {l}")
main()