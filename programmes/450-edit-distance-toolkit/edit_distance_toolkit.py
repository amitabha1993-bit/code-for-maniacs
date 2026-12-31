"""Edit distances with alignment operation reconstruction."""
def levenshtein(a,b):
    prev=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        cur=[i]
        for j,cb in enumerate(b,1):
            cur.append(min(prev[j]+1,cur[j-1]+1,prev[j-1]+(ca!=cb)))
        prev=cur
    return prev[-1]
def damerau_levenshtein(a,b):
    da={}; maxdist=len(a)+len(b)
    d=[[0]*(len(b)+2) for _ in range(len(a)+2)]
    d[0][0]=maxdist
    for i in range(len(a)+1): d[i+1][0]=maxdist; d[i+1][1]=i
    for j in range(len(b)+1): d[0][j+1]=maxdist; d[1][j+1]=j
    for i in range(1,len(a)+1):
        db=0
        for j in range(1,len(b)+1):
            i1=da.get(b[j-1],0); j1=db
            cost=1
            if a[i-1]==b[j-1]: cost=0; db=j
            d[i+1][j+1]=min(d[i][j]+cost,d[i+1][j]+1,d[i][j+1]+1,
                            d[i1][j1]+(i-i1-1)+1+(j-j1-1))
        da[a[i-1]]=i
    return d[len(a)+1][len(b)+1]
def hamming(a,b):
    if len(a)!=len(b): raise ValueError("equal lengths required")
    return sum(1 for x,y in zip(a,b) if x!=y)
def edit_operations(a,b):
    n,m=len(a),len(b)
    dp=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1): dp[i][0]=i
    for j in range(m+1): dp[0][j]=j
    for i in range(1,n+1):
        for j in range(1,m+1):
            dp[i][j]=min(dp[i-1][j]+1,dp[i][j-1]+1,dp[i-1][j-1]+(a[i-1]!=b[j-1]))
    ops=[]; i,j=n,m
    while i or j:
        if i and j and dp[i][j]==dp[i-1][j-1]+(a[i-1]!=b[j-1]):
            ops.append(("keep" if a[i-1]==b[j-1] else "substitute",a[i-1],b[j-1])); i-=1; j-=1
        elif i and dp[i][j]==dp[i-1][j]+1:
            ops.append(("delete",a[i-1],"")); i-=1
        else:
            ops.append(("insert","",b[j-1])); j-=1
    return list(reversed(ops))
if __name__=="__main__": print(levenshtein("kitten","sitting"),edit_operations("cat","cut"))
