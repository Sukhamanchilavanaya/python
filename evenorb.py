def fun(*a):
    i=1;
    s=0;
    while i<len(a):
           if a[i]%2==0:
               s+=a[i]
           i+=1
    print(s)
fun(10,20,30,40,50,60)
































