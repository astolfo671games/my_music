// Created @ 03.10.2026, 8:34:39 AM

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <stdbool.h>

int n(int p, int a, int b, int c){
    return p * a * b + c;
}

int d(int b, int x, int p, int c){
    return -b * x + p * b + c;
}

int f(int x, int a, int p, int b, int c){
    return n(p, a, b, c) / d(b, x, p, c);
}

int f2(int x, int t0, int t1, int t2){
    return t0 / (-t1 * x + t2);
}

int sum(int* arr, int len){
    int s = 0;
    for(int i = 0; i < len; i++) s += arr[i];
    return s;
}

bool all_eq(int* arr, int len, bool* chk_map){
    // for(int i = 0; i < len; i++)
    //     if(abs(arr[0] - arr[i]) > 1) return false;
    for(int i = 0; i < len; i++)
    if(arr[0] != arr[i] && chk_map[i]) return false;
    return true;
}

/*
0 1234 0
1 1468 234
2 1648 414
3 1849 615
4 1959 725
5 2199 965
6 2469 1235
7 2771 1537
8 2936 1702
*/

int main(){
    // int g[] = {0, 0, 0, 0, 0, 0, 0, 0, 0, 0};
    // for(int i=0;i<512;i++)g[(i^i+1)%9]++;
    // for(int k=0; k<sizeof(g)/sizeof(int); k++)printf("%d %d\n",k,g[k]);
    
    // for(int i=0;i<9;i++)
    // if(g[i+1])
    // if(!((i^i+1)%9))
    // if(i%32==31)
    // if((i^i+1)%9*351%2201%1879%1276%967%320+256 !=
    //   (~i&31?i^i+1:0)%9*863%5529%4695%3068%2247%576 &&
    //   (~i&31?i^i+1:0)%9)
    // printf("%d %d\n",i,
    // (i+1)*12/7-1
// "012345678"[i]%24*1937%13794%12022%10387%8720%7023%5196%3460%1703//+1234
    // "00335600337788440044431122335600"[i]%24*1606%11437%9967%8612%7229%5823%4308%2869%1412
    // "0123456789"[i]%24*351%2489%2201%1879%1580%1276%967%635%320
    // (~i&31?i^i+1:0)%9*863%5529%4695%3068%2247%576
    // "0123456789"[i]%24*341%2418%2138%1825%1535%1240%940%617%311+249)
    // /249.
    // (i^i+1)%9*351%2201%1879%1276%967%320,
    // ~-(i^i+1)%9*226%1131%934%581%397+287
    // (i^i+1)%9
    // );
    
    for(int t=0;t<64;t++)printf("%d %d\n",t,168>>t/8%8&56>>t%8&1);
    return 0;

    // int arr[] = {0, 30, 65, 83, 124, 170, 221, 249, 310};
    // int map[] = {0, 2, 4, 5, 7, 9, 11, 12, 14};
    // bool chk_map[] = {true, false, true, false,
    //                   true, true, true, true, true};
    // int fill_[] = {0, 0, 0, 0, 0, 0, 0, 0, 67};
    
    // int asf = 249;
    // // int _a = 630, _p = 43, _b = 2300, sub = 386, _c = -818;
    // int _a = 630, _p = 43, _b = 1714, sub = 389, _c = -822;
    
    int arr[] = {
0, 56, 0, 178, 0, 315, 390, 469, 553, 0, 736, 0, 941, 1053, 0, 1298, 0, 1572
    };
    
    /*0, 30, 65, 83, 124, 170, 221, 249, 310*/
    /*0, 3, 11, 2, 16, 35, 59, 60, 94*/
    
    int p = 0, h = 0;
    for(int k = 0; k < sizeof(arr) / sizeof(int); k++) arr[k] += h;
    int n_0 = arr[0], n_1 = arr[1],
    n_last = arr[sizeof(arr) / sizeof(int) - 1] + p;
    int a = n_last + n_1 - n_0 + 1, q = n_last + 1;
    
    printf("*%d", a);
    if(n_0) printf("+%d)", n_0);
    for(int k = sizeof(arr) / sizeof(int) - 1; k > 1; k--)
    if((a * k - arr[k]) % a)
    printf("%%%d", a * k - arr[k]);
    printf("%%%d", q);
    // puts("");}
    
    // for(int i = 0; i < sizeof(arr) / sizeof(int); i++)
    //     printf("%d - %d / %d = %d\n", arr[i] + asf,
    //     n(_p, _a, _b, _c), d(_b, i, _p, _c),
    //     f(map[i], _a, _p, _b, _c) - sub);
    
    // for(int64_t i=0;i<16;i++)
    // printf("%d %d %d\n", /*arr[i] + asf*/0, 
    // 46431438/(~(~i*12/7)*-1714+72880)-389);
    // 787333/(~(~i*12/7)*-29+1234)-390);
    // 54069/(~(~i*12/7)*-2+85)-388,
    // // 498585/(~(~i*12/7)*-18+773)-397
    // ~(54069/(~(~i*12/7)*2-85)+387)
    // ('0'+'x'+"0123456789abcdef"[i])%108%39
    // ,0
    // );
    
    // for(_p = 43; _p <= 43; _p++){
    //     printf("p - %d\n", _p);
    // for(_b = 2390; _b <= 2500; _b++){
    //     if(_b % 10 == 0) printf("b - %d\n", _b);
    //     for(_a = 100; _a <= 1000; _a++){
    //         for(_c = 0; _c <= 10000; _c++){
    //             for(int i = 0; i < sizeof(fill_) / sizeof(int); i++){
    //                 fill_[i] = f(map[i], _a, _p, _b, _c) - arr[i];
    //             }
    //             if(all_eq(fill_, sizeof(fill_) / sizeof(int))){
    //                 for(int i = 0; i < sizeof(fill_) / sizeof(int); i++){
    //                  printf("%d, ", fill_[i]);
    //             }
    //                 printf("a = %d, b = %d, c = %d, p = %d, \n",
    //                 _a, _b, _c, _p);
    //                 return 0;
    //             }
    //         }
    //     }
    // }
    // }
    
    // for(int t0 = 35300000; t0 <= 35310000; t0++){
    //     if(t0 % 100 == 0) printf("t0: %d\n", t0);
    //     for(int t1 = 1662; t1 <= 1732; t1++){
    //         for(int t2 = 72339; t2 <= 72935; t2++){
    //             for(int i = 0; i < sizeof(fill_) / sizeof(int); i++){
    //                 if(-t1 * map[i] + t2 == 0) break;
    //                 fill_[i] = f2(map[i], t0, t1, t2) - arr[i];
    //             }
    //             if(all_eq(fill_, sizeof(fill_) / sizeof(int), chk_map)){
    //                 printf("t0 = %d, t1 = %d, t2 = %d\n",
    //                 t0, t1, t2);
    //                 return 0;
    //             }
    //         }
    //     }
    // }
    
    return 0;
}
