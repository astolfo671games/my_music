#include<stdio.h>
main(){int n=0,i=0;while(i++<1e6){printf("%02hhx",n);n+=i/1e3+(i&64);}}
