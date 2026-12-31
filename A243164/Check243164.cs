using System;
using System.Diagnostics;

public static class Check243164 {
    const int Limit=100000000;
    // For odd numbers i>1 store their smallest factor, or 0 if prime.
    static readonly ushort[] SPF=new ushort[Limit/2+1];
    static readonly int[] factors = new int[16];
    static int count;
    static bool Prime(int i)=>i==2||(i>2&&(i&1)!=0&&SPF[i>>1]==0);
    static void Generate(){
        for(int i=3;i*i<=Limit;i+=2)
            if(Prime(i))
                for(int j=i*i;j<=Limit;j+=2*i)
                    if(SPF[j>>1]==0)SPF[j>>1]=(ushort)i;
    }
    static void Factor(int n){
        count=0;
        while(n>1){
            int q=(n&1)==0 ? 2 : SPF[n>>1];
            if(q==0)q=n;
            factors[count++]=q;
            do{n/=q;}while(n%q==0);
        }
    }
    static long Pow(long x,int e,long p){
        long ans=1;
        x%=p;
        for(;e>0;e>>=1,x=x*x%p)if((e&1)!=0)ans=ans*x%p;
        return ans;
    }
    static bool Generator(long x,int p){
        if(x%p==0)return false;
        for(int j=0;j<count;j++)if(Pow(x,(p-1)/factors[j],p)==1)return false;
        return true;
    }
    public static void Run(){
        Stopwatch sw=Stopwatch.StartNew();
        Generate();
        int n=0,last=0,maxFirst=0,maxSecond=0,n1=0,n2=0;
        for(int p=2;p<Limit;p++){
            if(!Prime(p))continue;
            last=p;
            if(++n<=6)continue;
            Factor(p-1);
            int q=2;
            while(q<n && (!Prime(q)||!Generator((long)q*n,p)))q++;
            if(q>=n)throw new Exception("Failure in (i) at n="+n);
            if(q>maxFirst){maxFirst=q;n1=n;}
            int k=1;
            while(k<n && !Generator((long)k*(n-k),p))k++;
            if(k>=n)throw new Exception("Failure in (ii) at n="+n);
            if(k>maxSecond){maxSecond=k;n2=n;}
        }
        Console.WriteLine($"test p<{Limit}; last p={last}; last n={n}; checked {n-6} indices");
        Console.WriteLine($"i: largest least prime q={maxFirst} at n={n1}");
        Console.WriteLine($"ii: largest least summand k={maxSecond} at n={n2}");
        Console.WriteLine($"PASS; elapsed {sw.Elapsed.TotalSeconds:F2} seconds");
    }
}
