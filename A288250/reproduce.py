"""Generate every frame, perform exhaustive search, compare the full witnesses."""
import argparse,concurrent.futures,os,subprocess
from pathlib import Path
from verify import decode
from frames import area as det3, frame
from itertools import product

if not __debug__:
    raise RuntimeError("Python assertions must be enabled")
root=Path(__file__).resolve().parent
os.chdir(root)

def check_classes(n):
    rows=(root/f"classes{n}.txt").read_text(encoding="utf8").splitlines()
    goal=2*n*n-9*n+(8 if n==22 else 9)
    seen=set()
    for line in rows:
        p=[tuple(int(x)-1 for x in pair.split(",")) for pair in line.split()]
        assert len(p)==n and all(len(v)==2 for v in p)
        text=f"P {n} {goal} "+" ".join(str(32*x+y) for x,y in p)
        area,key,orbit=decode(text)
        assert area==goal and orbit==8 and tuple(p)==key and key not in seen
        seen.add(key)
    assert len(seen)==[16,3,3,6,19,36,61,83][n-22]
    return seen

def run(n,jobs,exe):
    roots=frame(n)
    lines=[]
    for _,goal,b,E,T in roots:
        assert len(T)==1 and b in (0,1)
        # Every anchor or free point lies strictly on the inner side
        # of every nonincident fixed edge and of the single gap chord.
        u,v,w=T[0]
        V={p for e in E for p in e}
        xs=set(range(n))-{x for x,y in V}
        ys=set(range(n))-{y for x,y in V}
        F=set(product(xs,ys))
        assert w in F and u in V and v in V
        assert all(det3(a,b,p)>0 for a,b in E+[(u,v)] for p in F|V if p!=a and p!=b)
        if n>=23:
            assert E==[((1,0),(n-3,1)),((n-2,2),(n-1,n-2)),((n-1,n-2),(2,n-1)),((0,n-3),(1,0)),((2,n-1),(0,n-3))]
            assert T==[((n-3,1),(n-2,2),(n-4,3))]
        lines.append(" ".join(map(str,[n,goal,b,len(E),len(T)]+[i for row in E+T for p in row for i in p])))
    assert lines==(root/f"roots{n}.txt").read_text(encoding="utf8").splitlines()
    count=1 if n==22 else jobs
    def sub(i):
        data="\n".join([f"{i} {count}"]+lines)+"\n"
        result=subprocess.run([str(exe)],input=data,text=True,stdout=subprocess.PIPE,check=True)
        records=result.stdout.splitlines()
        summary=[x.split() for x in records if x.startswith("SUMMARY ")]
        assert len(summary)==len(lines)
        assert all(int(s[1])==n and int(s[2])==j for j,s in enumerate(summary,1))
        labels=[decode(x)for x in records if x.startswith("P ")]
        assert len(labels)==sum(int(s[4])for s in summary)
        return labels
    with concurrent.futures.ThreadPoolExecutor(count) as pool:
        labels=[x for part in pool.map(sub,range(count)) for x in part]
    best=max(a for a,p,o in labels)
    found={p for a,p,o in labels if a==best}
    established=check_classes(n)
    assert found==established
    print(f"n={n}, doubled area={best}, distinct classes={len(found)}, all records matched",flush=True)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("n",type=int,nargs="*")
    parser.add_argument("--jobs",type=int,default=1)
    parser.add_argument("--cc",default="cc")
    parser.add_argument("--witnesses",action="store_true")
    args=parser.parse_args()
    assert 1<=args.jobs<=32
    sizes=args.n or list(range(22,30))
    assert all(22<=n<=29 for n in sizes)
    if not args.witnesses:
        build=root/"build"
        build.mkdir(exist_ok=True)
        exe=build/("search.exe" if os.name=="nt" else "search")
        subprocess.run([args.cc,"-O3","-std=c99","search.c","-o",str(exe)],check=True)
    for n in sizes:
        if args.witnesses:
            print(f"n={n}, {len(check_classes(n))} distinct witnesses checked")
        else:
            run(n,args.jobs,exe)
if __name__=="__main__":main()
