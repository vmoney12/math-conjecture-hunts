// bucketed version: only records whose top `bits` bits of word 0 equal `bucket`
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int cmp16(const void*a,const void*b){ const u64*x=a,*y=b; if(x[0]!=y[0]) return x[0]<y[0]?-1:1; if(x[1]!=y[1]) return x[1]<y[1]?-1:1; return 0; }
int main(int argc,char**argv){ int bits=atoi(argv[1]); u64 bucket=strtoull(argv[2],0,10); long cap=1L<<20, k=0; u64*a=malloc(16*cap); u64 buf[2*65536];
  for(int i=3;i<argc;i++){ FILE*f=fopen(argv[i],"rb"); size_t r; while((r=fread(buf,16,65536,f))>0){ for(size_t j=0;j<r;j++){ u64 x=buf[2*j]; if((x>>(61-bits))!=bucket) continue; if(k==cap){cap*=2; a=realloc(a,16*cap);} a[2*k]=x; a[2*k+1]=buf[2*j+1]; k++; } } fclose(f); }
  qsort(a,k,16,cmp16); long distinct=0,dup=0;
  for(long i=0;i<k;){ long j=i+1; while(j<k&&a[2*j]==a[2*i]&&a[2*j+1]==a[2*i+1]) j++; distinct++; if(j-i>1){dup++; printf("%016lx %016lx %ld\n",a[2*i],a[2*i+1],j-i);} i=j; }
  fprintf(stderr,"bucket %lu records %ld distinct %ld dupgroups %ld\n",bucket,k,distinct,dup); return 0; }
