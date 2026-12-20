
#include <stdint.h>
static uint64_t s0, s1;
static inline uint64_t nxt(void){ uint64_t a=s0, b=s1; s0=b; a^=a<<23; s1=a^b^(a>>17)^(b>>26); return s1+b; }
static inline double urand(void){ return (nxt()>>11)*(1.0/9007199254740992.0); }
static void seedrng(uint64_t s){ uint64_t z=s+0x9E3779B97F4A7C15ULL; for(int i=0;i<2;i++){ z+=0x9E3779B97F4A7C15ULL; uint64_t x=z; x=(x^(x>>30))*0xBF58476D1CE4E5B9ULL; x=(x^(x>>27))*0x94D049BB133111EBULL; x^=x>>31; if(i==0)s0=x; else s1=x;} for(int i=0;i<20;i++) nxt(); }

#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int c, char**v){ int L=atoi(v[1]); double T=atof(v[2]); long eq=atol(v[3]), ms=atol(v[4]); seedrng(atoll(v[5]));
 int N=L*L*L; int *s=malloc(N*sizeof(int)); for(int i=0;i<N;i++) s[i]=1; double w[25]; for(int d=0;d<25;d++) w[d]=exp(-(d)/T);
 long M=N; double m2=0,m4=0,ma=0;
 for(long sw=0; sw<eq+ms; sw++){ for(int a=0;a<N;a++){ int i=nxt()%N; int x=i%L, y=(i/L)%L, z=i/(L*L);
   int nb=s[(x+1)%L+L*y+L*L*z]+s[(x+L-1)%L+L*y+L*L*z]+s[x+L*((y+1)%L)+L*L*z]+s[x+L*((y+L-1)%L)+L*L*z]+s[x+L*y+L*L*((z+1)%L)]+s[x+L*y+L*L*((z+L-1)%L)];
   int dE=2*s[i]*nb; if(dE<=0 || urand()<w[dE]){ s[i]=-s[i]; M+=2*s[i]; } }
  if(sw>=eq){ double m=(double)M/N; m2+=m*m; m4+=m*m*m*m; ma+=fabs(m);} }
 printf("%.10g %.10g %.10g\n", ma/ms, m2/ms, m4/ms); return 0; }
