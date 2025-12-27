def mn(s):
    n=len(s)
    n=n+1
    k=n*(n+1)//2
    a=0
    for i in range(len(s)):
        a+=s[i] 
    return k-a
v=list(map(int,input().split()))
print(mn(v))
            