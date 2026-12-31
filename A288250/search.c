/*
 Integer enumeration of all maximum-area polygons from frames.py.
 C99. The explicit prototypes let the same code build with the lean
 Windows toolchain even in the absence of standard include headers.
*/
extern int printf(const char*, ...);
extern int scanf(const char*, ...);
extern void exit(int);
typedef unsigned int U;
typedef unsigned long long L;
typedef struct {int a,b,c;} Edge;
#define X(p) ((p)>>5)
#define Y(p) ((p)&31)
#define B(x) (1u<<(x))
#define BITX(p) B(X(p))
#define BITY(p) B(Y(p))
#define P(x,y) (32*(x)+(y))
#define MAX 32
#define ASSERT(x) do {if(!(x)){printf("error line %d\n",__LINE__);exit(2);}}while(0)
static inline int abs1(int x){return x<0?-x:x;}
static inline int gcd(int a,int b){while(b){int r=a%b;a=b;b=r;}return a;}
static inline int cross(int a,int b){return X(a)*Y(b)-Y(a)*X(b);}
static inline int area(int a,int b,int c){
 return (X(b)-X(a))*(Y(c)-Y(a))-(Y(b)-Y(a))*(X(c)-X(a));
}
static inline int dsq(int a,int b){int x=X(a)-X(b),y=Y(a)-Y(b);return x*x+y*y;}
static inline int sep(int a,int b,int c,int d){return (a>c && a>d && b>c && b>d)||(a<c && a<d && b<c && b<d);}
static inline int clash(int a,int b,int c,int d){
 if(a==c||a==d||b==c||b==d)return 0;
 if(sep(X(a),X(b),X(c),X(d))||sep(Y(a),Y(b),Y(c),Y(d)))return 0;
 return area(a,b,c)*area(a,b,d)<=0 && area(c,d,a)*area(c,d,b)<=0;
}
static inline int flip(int a,int b,int c,int d){
 // If adjacent triangles bound a convex quadrilateral, the minimum
 // squared-length triangulation cannot have a strictly shorter flip.
 return dsq(c,d)<dsq(a,b) && area(c,d,a)*area(c,d,b)<0;
}
static inline int slope(int a,int b){
 int x=X(a)-X(b),y=Y(a)-Y(b);
 int g=gcd(abs1(x),abs1(y));if(x<0)g=-g;
 return (x/g)*64+y/g+32;
}
static Edge todo[MAX*2],fixed[MAX*2];
static int next[MAX*MAX],used[2048],n,goal;
static L nodes,sols,cnt;static int slot=0,slots=1;
typedef struct {U mask; unsigned char y[32];} List;
static List table[1024][1024][2];
static inline int point(void){int x,y;ASSERT(scanf("%d%d",&x,&y)==2);return P(x,y);}
static void init(void){
 for(int ax=0;ax<n;ax++)for(int ay=0;ay<n;ay++)for(int bx=0;bx<n;bx++)if(bx!=ax)for(int by=0;by<n;by++)if(by!=ay){
    List *entry=table[P(ax,ay)][P(bx,by)];
    for(int i=0;i<2;i++){
      entry[i].mask=0;
      for(int x=0;x<n;x++){
        int t=(i+1)+(by-ay)*(x-ax);
        if(t%(bx-ax)!=0)continue;
        int y=ay+t/(bx-ax);
        if(y<0||y>=n)continue;
        entry[i].mask|=B(x);entry[i].y[x]=(unsigned char)y;
      }
    }
 }
}
static inline int install(int nf,int a,int b){
 int id=slope(a,b);
 if(used[id])return 0;
 used[id]=1;fixed[nf]=(Edge){a,b,0};return 1;
}
static inline void uninstall(int nf){used[slope(fixed[nf].a,fixed[nf].b)]=0;}
static void emit(int nf){
 ASSERT(nf==n);int h=0;U x=0,y=0;
 for(int i=0;i<n;i++){
  int a=fixed[i].a,b=fixed[i].b;
  ASSERT(!(x&BITX(a))&&!(y&BITY(a)));x|=BITX(a);y|=BITY(a);
  h+=cross(a,b);next[a]=b;
  for(int j=0;j<i;j++){
   int c=fixed[j].a,d=fixed[j].b;
   ASSERT(!clash(a,b,c,d)&&slope(a,b)!=slope(c,d));
  }
 }
 ASSERT(h>=goal);
 sols++;
 printf("P %d %d",n,h);
 int q=fixed[0].a;
 for(int i=0;i<n;i++){printf(" %d",q);q=next[q];}
 ASSERT(q==fixed[0].a);
 printf("\n");
}
static inline int valid(int a,int b,int c,int nf,int nt) {
 // Fresh a--c and c--b edges must avoid all other boundary edges.
 for(int i=nt-1;i>=0;i--){
  int u=todo[i].a,v=todo[i].b;
  if(clash(a,c,u,v)||clash(c,b,u,v))return 0;
 }
 for(int i=nf-1;i>=0;i--){
  int u=fixed[i].a,v=fixed[i].b;
  if(clash(a,c,u,v)||clash(c,b,u,v))return 0;
 }
 return 1;
}
static void visit(int nf,int nt,U xx,U yy,int budget){
 nodes++;
 if(!nt){if(!xx)emit(nf);return;}
 Edge e=todo[--nt];int a=e.a,b=e.b;
 if(install(nf,a,b)){
  visit(nf+1,nt,xx,yy,budget);
  uninstall(nf);
 }
 List *l=table[a][b];
 for(int i=0;i<=budget;i++){
  U avail=l[i].mask & xx;
  while(avail){
   int x=__builtin_ctz(avail);avail&=avail-1;
   int y=l[i].y[x];
   if(!(yy&B(y)))continue;
   int c=P(x,y);
   if(flip(a,b,e.c,c))continue;
   if(!valid(a,b,c,nf,nt))continue;
   if(n>=23&&nt+nf==13&&cnt++%slots!=(U)slot)continue;
   int k=dsq(a,c)>dsq(b,c); todo[nt+k]=(Edge){a,c,b};todo[nt+1-k]=(Edge){c,b,a};
   visit(nf,nt+2,xx^B(x),yy^B(y),budget-i);
  }
 }
 todo[nt]=e;
}
int main(){ASSERT(scanf("%d%d",&slot,&slots)==2 && slots>=1 && slot>=0&&slot<slots);
 int budget,nf,tri,last=0,sys=0;
 while(scanf("%d%d%d%d%d",&n,&goal,&budget,&nf,&tri)==5){
  ASSERT(n<=31&&budget>=0&&budget<=1&&tri==1);
  if(n!=last)init();last=n;
  U xx=B(n)-1,yy=xx;
  for(int i=0;i<nf;i++){
   int a=point(),b=point();
   ASSERT(install(i,a,b));xx&=~(BITX(a)|BITX(b));yy&=~(BITY(a)|BITY(b));
  }
  int a=point(),b=point(),c=point();
  xx&=~(BITX(a)|BITX(b)|BITX(c));yy&=~(BITY(a)|BITY(b)|BITY(c));
  ASSERT(area(a,b,c)>0);
  todo[0]=(Edge){a,c,b};todo[1]=(Edge){c,b,a};
  nodes=sols=cnt=0;
  if(n>=23){
   ASSERT(a==P(n-3,1)&&b==P(n-2,2)&&c==P(n-4,3)&&!budget);
   for(int x=2;x<n-3;x++) for(int y=4;y<n-1;y++){
      if(area(a,c,P(x,y))!=1)continue;
      for(int u=2;u<n-3;u++)for(int v=4;v<n-1;v++){
         if(area(c,b,P(u,v))!=1||x==u||y==v)continue;
         ASSERT(clash(a,P(x,y),P(u,v),b));
      }
   }
   // One child must be flat. The frame and endpoints are mirror-symmetric.
   ASSERT(install(nf,c,b));
   visit(nf+1,1,xx,yy,budget);
   uninstall(nf);
  } else if(valid(a,b,c,nf,0))visit(nf,2,xx,yy,budget);
  printf("SUMMARY %d %d %llu %llu\n",n,++sys,nodes,sols);
  while(nf)uninstall(--nf);
 }
}

