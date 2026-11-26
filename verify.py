from itertools import product

def kind(a,b):
    if a+b==4: return None
    if a==2: return 2
    if b==2: return 3
    return 0 if a==b else 1

def run():
    T=((1,2,0,1),(1,1,0,1),(1,2,0,0),(0,0,3,0))
    counts=[0]*4
    for a,b in product(range(5), repeat=2):
        j=kind(a,b)
        if j is None: continue
        counts[j]+=1
        row=[0]*4
        for c in range(5):
            if a+c!=4 and b+c!=4:
                row[kind(b,c)]+=1
        assert tuple(row)==T[j]
    assert counts==[4,8,4,4]
    def step(v):
        return [sum(row[j]*m for m,row in zip(v,T)) for j in range(4)]
    seq=[]
    for _ in range(8):
        counts=step(counts)
        seq.append(sum(counts))
    assert seq[:4]==[64,208,676,2196]
    for i in range(4,8):
        assert seq[i]==2*seq[i-1]+seq[i-2]+9*seq[i-3]+3*seq[i-4]
    print("20 suffixes, 4 classes; first four:",*seq[:4])
if __name__=="__main__":
    run()
