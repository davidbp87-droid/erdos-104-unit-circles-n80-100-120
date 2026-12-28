#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
static int P,C,n;
static int *deg,**inc,*cnt,*cur,*inS,*bestS;
static double W[64];
static unsigned long long rngstate;
static unsigned long long rnd(void){rngstate^=rngstate<<13;rngstate^=rngstate>>7;rngstate^=rngstate<<17;return rngstate;}
static double rndd(void){return (rnd()>>11)*(1.0/9007199254740992.0);}
static double objective(void){double s=0;for(int i=0;i<C;i++)s+=W[cnt[i]<63?cnt[i]:63];return s;}
static int realcount(void){int s=0;for(int i=0;i<C;i++)if(cnt[i]>=3)s++;return s;}
static void rebuild(void){memset(cnt,0,C*sizeof(int));memset(inS,0,P*sizeof(int));for(int i=0;i<n;i++){inS[cur[i]]=1;for(int k=0;k<deg[cur[i]];k++)cnt[inc[cur[i]][k]]++;}}
static void savebest(const char*path,double obj){FILE*f=fopen(path,"w");fprintf(f,"%d %d %.6f\n",n,realcount(),obj);for(int i=0;i<n;i++)fprintf(f,"%d%c",bestS[i],i+1==n?'\n':' ');fclose(f);}
int main(int argc,char**argv){
 if(argc<6){fprintf(stderr,"usage: sa104 incidence.txt n iters seed out.txt [init.txt]\n");return 2;}
 FILE*f=fopen(argv[1],"r");if(!f){perror("open");return 1;}
 if(fscanf(f,"%d %d",&P,&C)!=2)return 1;
 deg=malloc(P*sizeof(int));inc=malloc(P*sizeof(int*));
 for(int i=0;i<P;i++){if(fscanf(f,"%d",&deg[i])!=1)return 1;inc[i]=malloc((deg[i]?deg[i]:1)*sizeof(int));for(int k=0;k<deg[i];k++)if(fscanf(f,"%d",&inc[i][k])!=1)return 1;}
 fclose(f);
 n=atoi(argv[2]);long long iters=atoll(argv[3]);rngstate=strtoull(argv[4],0,10)*2685821657736338717ULL+1;
 const char*out=argv[5];
 W[0]=0;W[1]=0.03;W[2]=0.25;for(int i=3;i<64;i++)W[i]=1+0.004*(i-3);
 cnt=calloc(C,sizeof(int));cur=malloc(n*sizeof(int));inS=calloc(P,sizeof(int));bestS=malloc(n*sizeof(int));
 if(argc>6){
   FILE*g=fopen(argv[6],"r");int nn,cc;double oo;
   if(!g||fscanf(g,"%d %d %lf",&nn,&cc,&oo)!=3){fprintf(stderr,"bad init\n");return 1;}
   int m=nn<n?nn:n;for(int i=0;i<m;i++)if(fscanf(g,"%d",&cur[i])!=1)return 1;fclose(g);
   rebuild(); // cnt/inS only first? rebuild uses n and cur beyond m uninitialized: fix below
   // redo properly:
   memset(cnt,0,C*sizeof(int));memset(inS,0,P*sizeof(int));
   for(int i=0;i<m;i++){inS[cur[i]]=1;for(int k=0;k<deg[cur[i]];k++)cnt[inc[cur[i]][k]]++;}
   for(int i=m;i<n;i++){int best=-1;double bg=-1e100;for(int p=0;p<P;p++)if(!inS[p]){double g=0;for(int k=0;k<deg[p];k++){int c=cnt[inc[p][k]];g+=W[c+1]-W[c];}if(g>bg){bg=g;best=p;}}cur[i]=best;inS[best]=1;for(int k=0;k<deg[best];k++)cnt[inc[best][k]]++;}
 }else{
   // greedy randomized: repeatedly pick among top gains with noise
   memset(cnt,0,C*sizeof(int));memset(inS,0,P*sizeof(int));
   for(int i=0;i<n;i++){int best=-1;double bg=-1e100;for(int p=0;p<P;p++)if(!inS[p]){double g=0;for(int k=0;k<deg[p];k++){int c=cnt[inc[p][k]];g+=W[c+1]-W[c];}g+=0.05*rndd();if(g>bg){bg=g;best=p;}}cur[i]=best;inS[best]=1;for(int k=0;k<deg[best];k++)cnt[inc[best][k]]++;}
 }
 double obj=objective(),best=obj;memcpy(bestS,cur,n*sizeof(int));savebest(out,best);
 printf("start n=%d count=%d obj=%.3f\n",n,realcount(),obj);fflush(stdout);
 int *aff=malloc(4096*sizeof(int));int *seen=calloc(C,sizeof(int));int stamp=1;
 for(long long it=0;it<iters;it++){
   double T=0.35*(1-(double)it/iters)+0.005;
   int ai=rnd()%n;int a=cur[ai];int b=rnd()%P;if(inS[b])continue;
   int na=0;stamp++;
   for(int k=0;k<deg[a];k++){int c=inc[a][k];if(seen[c]!=stamp){seen[c]=stamp;aff[na++]=c;}}
   for(int k=0;k<deg[b];k++){int c=inc[b][k];if(seen[c]!=stamp){seen[c]=stamp;aff[na++]=c;}}
   double before=0;for(int k=0;k<na;k++)before+=W[cnt[aff[k]]];
   for(int k=0;k<deg[a];k++)cnt[inc[a][k]]--;
   for(int k=0;k<deg[b];k++)cnt[inc[b][k]]++;
   double after=0;for(int k=0;k<na;k++)after+=W[cnt[aff[k]]];
   double delta=after-before;
   if(delta>=0||rndd()<exp(delta/T)){
     cur[ai]=b;inS[a]=0;inS[b]=1;obj+=delta;
     if(obj>best+1e-9){best=obj;memcpy(bestS,cur,n*sizeof(int));savebest(out,best);printf("it %lld count=%d obj=%.3f\n",it,realcount(),best);fflush(stdout);}
   }else{
     for(int k=0;k<deg[b];k++)cnt[inc[b][k]]--;
     for(int k=0;k<deg[a];k++)cnt[inc[a][k]]++;
   }
   if((it+1)%2000000==0){printf("it %lld curcount=%d curobj=%.3f best=%.3f\n",it+1,realcount(),obj,best);fflush(stdout);}
 }
 // hill climb from best: best swap repeatedly
 memcpy(cur,bestS,n*sizeof(int));rebuild();obj=objective();
 for(int round=0;round<200;round++){
   double bestdelta=1e-9;int bai=-1,bb=-1;
   for(int ai=0;ai<n;ai++){int a=cur[ai];
     for(int b=0;b<P;b++)if(!inS[b]){
       int na=0;stamp++;
       for(int k=0;k<deg[a];k++){int c=inc[a][k];if(seen[c]!=stamp){seen[c]=stamp;aff[na++]=c;}}
       for(int k=0;k<deg[b];k++){int c=inc[b][k];if(seen[c]!=stamp){seen[c]=stamp;aff[na++]=c;}}
       double before=0;for(int k=0;k<na;k++)before+=W[cnt[aff[k]]];
       for(int k=0;k<deg[a];k++)cnt[inc[a][k]]--;
       for(int k=0;k<deg[b];k++)cnt[inc[b][k]]++;
       double after=0;for(int k=0;k<na;k++)after+=W[cnt[aff[k]]];
       for(int k=0;k<deg[b];k++)cnt[inc[b][k]]--;
       for(int k=0;k<deg[a];k++)cnt[inc[a][k]]++;
       if(after-before>bestdelta){bestdelta=after-before;bai=ai;bb=b;}
     }
   }
   if(bai<0)break;
   int a=cur[bai];for(int k=0;k<deg[a];k++)cnt[inc[a][k]]--;for(int k=0;k<deg[bb];k++)cnt[inc[bb][k]]++;
   cur[bai]=bb;inS[a]=0;inS[bb]=1;obj+=bestdelta;
   printf("hill round %d count=%d obj=%.3f\n",round,realcount(),obj);fflush(stdout);
 }
 if(obj>best){best=obj;memcpy(bestS,cur,n*sizeof(int));savebest(out,best);}
 printf("FINAL n=%d count=%d obj=%.6f out=%s\n",n,realcount(),best,out);
 return 0;
}
