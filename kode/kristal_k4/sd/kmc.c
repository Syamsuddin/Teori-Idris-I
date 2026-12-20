
#include <stdint.h>
static uint64_t s0, s1;
static inline uint64_t nxt(void){ uint64_t a=s0, b=s1; s0=b; a^=a<<23; s1=a^b^(a>>17)^(b>>26); return s1+b; }
static inline double urand(void){ return (nxt()>>11)*(1.0/9007199254740992.0); }
static void seedrng(uint64_t s){ uint64_t z=s+0x9E3779B97F4A7C15ULL; for(int i=0;i<2;i++){ z+=0x9E3779B97F4A7C15ULL; uint64_t x=z; x=(x^(x>>30))*0xBF58476D1CE4E5B9ULL; x=(x^(x>>27))*0x94D049BB133111EBULL; x^=x>>31; if(i==0)s0=x; else s1=x;} for(int i=0;i<20;i++) nxt(); }

#include <stdio.h>
#include <stdlib.h>
#include <math.h>
/* kmc G.bin S.bin rho0.bin n k T equil meas seed mode thin out  (mode 0: moments, mode 1: state histogram, n<=24) */
static double *G,*S,*rho,*phi; static int n,k;
static double *rd(const char*f,long m){ FILE*F=fopen(f,"rb"); double*a=malloc(m*sizeof(double)); if(fread(a,sizeof(double),m,F)!=(size_t)m){fprintf(stderr,"read %s\n",f);exit(1);} fclose(F); return a; }
int main(int c,char**v){ G=rd(v[1],0+(long)atoi(v[4])*atoi(v[4])); n=atoi(v[4]); k=atoi(v[5]); S=rd(v[2],n); rho=rd(v[3],n);
 double T=atof(v[6]); long eq=atol(v[7]), ms=atol(v[8]); seedrng(atoll(v[9])); int mode=atoi(v[10]); long thin=atol(v[11]); FILE*out=fopen(v[12],"w");
 int nc=n/k; phi=calloc(n,sizeof(double)); for(int i=0;i<n;i++) for(int j=0;j<n;j++) phi[i]+=G[(long)i*n+j]*rho[j];
 double E=0; for(int i=0;i<n;i++) E+=0.5*rho[i]*phi[i]; double MS=0; for(int i=0;i<n;i++) MS+=rho[i]*S[i];
 double *d=malloc(k*sizeof(double)); long acc_s=0,try_s=0,acc_f=0,try_f=0;
 double sE=0,sE2=0,sM2=0,sM4=0,sMa=0; long nsamp=0; long *hist=NULL; if(mode==1) hist=calloc(1L<<n,sizeof(long));
 long tot=(eq+ms)*(long)n;
 for(long t=0;t<tot;t++){
  if(urand()<0.1){ int cc=nxt()%nc, *dummy=0; int nf=0; for(int a=0;a<k;a++) if(rho[cc*k+a]>0) nf++; try_f++;
    if(2*nf==k){ double dE=0; for(int a=0;a<k;a++){ d[a]=-2*rho[cc*k+a]; dE+=d[a]*phi[cc*k+a]; }
      for(int a=0;a<k;a++) for(int b=0;b<k;b++) dE+=0.5*d[a]*G[(long)(cc*k+a)*n+cc*k+b]*d[b];
      if(dE<=0 || urand()<exp(-dE/T)){ acc_f++; for(int a=0;a<k;a++){ int x=cc*k+a; MS+=d[a]*S[x]; rho[x]+=d[a]; double da=d[a]; for(int i=0;i<n;i++) phi[i]+=G[(long)i*n+x]*da; } E+=dE; } }
  } else { int i=nxt()%n, j; if(urand()<0.5) j=(i/k)*k+nxt()%k; else j=nxt()%n; try_s++;
    if(rho[i]!=rho[j]){ int p=rho[i]>0?i:j, m=rho[i]>0?j:i; /* p: +1/2 -> -1/2, m: -1/2 -> +1/2 */
      double dE=(phi[m]-phi[p])+0.5*(G[(long)p*n+p]+G[(long)m*n+m]-2*G[(long)p*n+m]);
      if(dE<=0 || urand()<exp(-dE/T)){ acc_s++; rho[p]=-0.5; rho[m]=0.5; MS+=S[m]-S[p]; for(int q=0;q<n;q++) phi[q]+=G[(long)q*n+m]-G[(long)q*n+p]; E+=dE; } } }
  if(t>=eq*(long)n){ long u=t-eq*(long)n;
    if(mode==0 && (u+1)%n==0){ double M=MS/(10.0*nc*(k/20.0)*(20.0/k)); M=MS/(0.5*n); sE+=E; sE2+=E*E; sM2+=M*M; sM4+=M*M*M*M; sMa+=fabs(M); nsamp++; }
    if(mode==1 && (u+1)%thin==0){ long code=0; for(int x=0;x<n;x++) if(rho[x]>0) code|=1L<<x; hist[code]++; nsamp++; } } }
 double Ed=0; for(int i=0;i<n;i++){ double p=0; for(int j=0;j<n;j++) p+=G[(long)i*n+j]*rho[j]; Ed+=0.5*rho[i]*p; }
 if(mode==0) fprintf(out,"%.12g %.12g %.12g %.12g %.12g %ld %.12g %.12g %.6g %.6g\n", sE/nsamp, sE2/nsamp, sM2/nsamp, sM4/nsamp, sMa/nsamp, nsamp, E, Ed, (double)acc_s/try_s, try_f?(double)acc_f/try_f:0.0);
 else { for(long q=0;q<(1L<<n);q++) if(hist[q]) fprintf(out,"%ld %ld\n",q,hist[q]); fprintf(out,"# %.12g %.12g\n",E,Ed); }
 fclose(out); return 0; }
