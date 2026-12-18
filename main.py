import os,sys
sys.setrecursionlimit(10000)
def solve_puzzle(N,grid,cons):
    # greater[a]=list of cells that must be > a ; less[a]=cells < a
    greater=[[] for _ in range(N*N)];less=[[] for _ in range(N*N)]
    for r1,c1,r2,c2 in cons:
        a=r1*N+c1;b=r2*N+c2
        greater[a].append(b);less[b].append(a)
    row=[0]*N;col=[0]*N
    for r in range(N):
        for c in range(N):
            v=grid[r][c]
            if v: row[r]|=1<<v;col[c]|=1<<v
    full=sum(1<<v for v in range(1,N+1))
    cells=[r*N+c for r in range(N) for c in range(N) if not grid[r][c]]
    def rec(k):
        if k==len(cells): return True
        # MRV
        best=-1;bestmask=0;bestcnt=99
        for i in range(k,len(cells)):
            cell=cells[i];r,c=divmod(cell,N)
            mask=full & ~row[r] & ~col[c]
            # inequality bounds from assigned neighbors
            lo=1;hi=N
            for b in greater[cell]:
                bv=grid[b//N][b%N]
                if bv: hi=min(hi,bv-1)
            for b in less[cell]:
                bv=grid[b//N][b%N]
                if bv: lo=max(lo,bv+1)
            m=0
            for v in range(lo,hi+1):
                if mask>>v & 1: m|=1<<v
            cnt=bin(m).count('1')
            if cnt==0: return False
            if cnt<bestcnt:
                bestcnt=cnt;best=i;bestmask=m
                if cnt==1: break
        cells[k],cells[best]=cells[best],cells[k]
        cell=cells[k];r,c=divmod(cell,N)
        m=bestmask
        while m:
            bit=m & -m;v=bit.bit_length()-1;m-=bit
            grid[r][c]=v;row[r]|=bit;col[c]|=bit
            if rec(k+1): return True
            grid[r][c]=0;row[r]&=~bit;col[c]&=~bit
        cells[k],cells[best]=cells[best],cells[k]
        return False
    rec(0)
    return grid
def solve(text):
    nums=list(map(int,text.split()))
    if not nums: return ''
    it=iter(nums);T=next(it);out=[]
    for _ in range(T):
        N=next(it);K=next(it)
        grid=[[next(it) for _ in range(N)] for _ in range(N)]
        cons=[(next(it),next(it),next(it),next(it)) for _ in range(K)]
        g=solve_puzzle(N,grid,cons)
        out.extend(' '.join(map(str,row)) for row in g)
    return '\n'.join(out)+'\n'
def main():
    if os.path.isdir('/input') and os.listdir('/input'):
        name=sorted(os.listdir('/input'))[0]
        data=open('/input/'+name).read()
        os.makedirs('/output',exist_ok=True)
        open('/output/'+name.rsplit('.',1)[0]+'.out','w').write(solve(data))
    else:
        sys.stdout.write(solve(sys.stdin.read()))
main()
