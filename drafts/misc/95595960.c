// Created @ 01.08.2026, 1:59:31 AM

#include <stdio.h>
#include <stdint.h>

int main(){
    // for(int64_t t=7340000;t<7341000;t++){
    // printf("%d %d %.12lf %d %d\n", t, 
    // t&t/2&t/4&2097151, t%(1<<21)/4096.,
    // (int)((t&t/2&t/4&2097151)*(t%(1<<21)/4096.)),
    // (int)((t&t/2&t/4&2097151)*(t%(1<<21)/4096.))&255
    // );}
    // int t = 0;
    // while((t&t/2&t/4) < 2097152) t++;
    // printf("%d", t);
    int64_t t = 524292;
    printf("%hhu", t);

    return 0;
}