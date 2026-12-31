import statistics as st
def rk(a):
    o=sorted(range(len(a)),key=lambda i:a[i]); r=[0]*len(a); i=0
    while i<len(a):
        j=i
        while j+1<len(a) and a[o[j+1]]==a[o[i]]: j+=1
        for t in range(i,j+1): r[o[t]]=(i+j)/2
        i=j+1
    return r
sp=lambda x,y: st.correlation(rk(x),rk(y)) if len(x)>4 else float('nan')
