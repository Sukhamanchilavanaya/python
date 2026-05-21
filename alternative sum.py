def fun(*a):
    i=0
    c=0
    s=0
    while i<len(a):
        if c%2==0:
            s+=a[i]
            i+=1
    print(s)
fun(1,2,3,4,5,7,7,8,8,10)

