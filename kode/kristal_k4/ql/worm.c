#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
/* usage: worm graph.bin nworm_per_meas nmeas ntherm seed out.bin [histmode]
   graph.bin: int32 n, int32 m, int32 maxdeg; int32 lu[m], lv[m] (lu in A); double d[m][3] (A->B);
              int32 deg[n]; int32 adj[n][maxdeg]; int32 dimer0[n] (link index)
   out: per measurement double J[3]; histmode: also writes int64 hash of dimer config */
static uint64_t s[2];
static inline uint64_t nx(void){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb"); int n,m,md; fread(&n,4,1,f);fread(&m,4,1,f);fread(&md,4,1,f);
  int*lu=malloc(4*m),*lv=malloc(4*m); double*d=malloc(24*m); fread(lu,4,m,f);fread(lv,4,m,f);fread(d,8,3*m,f);
  int*deg=malloc(4*n),*adj=malloc(4*n*md),*dim=malloc(4*n); fread(deg,4,n,f);fread(adj,4,n*md,f);fread(dim,4,n,f);fclose(f);
  long nw=atol(argv[2]),nm=atol(argv[3]),nt=atol(argv[4]); s[0]=atol(argv[5])*0x9E3779B97F4A7C15ULL+1; s[1]=0xBF58476D1CE4E5B9ULL^s[0];
  int hist=argc>7?atoi(argv[7]):0;
  FILE*o=fopen(argv[6],"wb"); double J[3]={0,0,0}; long tot=nt+nw*nm; long steps=0;
  for(long w=0;w<tot;w++){
    int a=nx()%n; int l0=dim[a]; int b=(lu[l0]==a)?lv[l0]:lu[l0]; dim[a]=-1; dim[b]=-1; for(int k=0;k<3;k++)J[k]-=d[3*l0+k];
    while(1){ int l=adj[b*md+nx()%deg[b]]; int c=(lu[l]==b)?lv[l]:lu[l]; dim[b]=l; for(int k=0;k<3;k++)J[k]+=d[3*l+k]; steps++;
      if(c==a){dim[a]=l;break;}
      int l2=dim[c]; int dd=(lu[l2]==c)?lv[l2]:lu[l2]; dim[c]=l; dim[dd]=-1; for(int k=0;k<3;k++)J[k]-=d[3*l2+k]; b=dd; }
    if(w>=nt && (w-nt)%nw==nw-1){ fwrite(J,8,3,o);
      if(hist){ uint64_t h=1469598103934665603ULL; for(int i=0;i<n;i++){h^=(uint64_t)dim[i];h*=1099511628211ULL;} fwrite(&h,8,1,o);} }
  }
  fclose(o); fprintf(stderr,"mean worm len %.2f\n",(double)steps/tot); return 0;}
