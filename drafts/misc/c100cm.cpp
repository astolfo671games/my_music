#include <cstdio>
#include <cstdint>
#include <cmath>
#define LENGTH 1048576

using namespace std;
FILE* file;
FILE* fheader;
uint8_t buffer[LENGTH];

//void transform(int *n, int i){
//    *n += i/(1e9/~i)+(i&1024/8);
//}

uint8_t transform(int i){
    return (sin(i / 1e5) + 1) * 127;
}

int main(){
    int i = 0;
    uint8_t n = 0;
    file = fopen("music.wav", "w+b");
    fheader = fopen("header.wav", "r+b");
    char header[44];
    fread(&header, 44, 1, fheader);
    fwrite(&header, 44, 1, file);
    while(i++ < LENGTH){
        n = transform(i);
//        transform(&n, i);
//        if(i % 1000 == 0) printf("%f\n", ~i/1e4);
        buffer[i - 1] = n;
    }
    fwrite(&buffer, LENGTH, 1, file);
    fflush(file);
    fclose(file);
    fclose(fheader);
    return 0;
}
