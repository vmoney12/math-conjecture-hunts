// read 16-byte fingerprint files, sort, report #records, #distinct, and duplicate fingerprints
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int cmp16(const void*a,const void*b){ const u64*x=a,*y=b; if(x[0]!=y[0]) return x[0]<y[0]?-1:1; if(x[1]!=y[1]) return x[1]<y[1]?-1:1; return 0; }
int main(int argc,char**argv){ long tot=0; for(int i=1;i<argc;i++){ FILE*f=fopen(argv[i],"rb"); fseek(f,0,SEEK_END); tot+=ftell(f)/16; fclose(f);} 
  u64*a=malloc(16*(size_t)tot); long k=0; for(int i=1;i<argc;i++){ FILE*f=fopen(argv[i],"rb"); k+=fread(a+2*k,16,tot-k,f); fclose(f);} 
  qsort(a,k,16,cmp16); long distinct=0, dupgroups=0;
  for(long i=0;i<k;){ long j=i+1; while(j<k && a[2*j]==a[2*i] && a[2*j+1]==a[2*i+1]) j++; distinct++; if(j-i>1){ dupgroups++; if(dupgroups<=200000) printf("%016lx %016lx %ld\n",a[2*i],a[2*i+1],j-i);} i=j; }
  fprintf(stderr,"records %ld distinct %ld dupgroups %ld\n",k,distinct,dupgroups); return 0; }
