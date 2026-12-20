// B86-PARTS:
// TODO: Fill a caller-owned two-element array without writing past it. Return the used count and print 2 0 10: two elements containing zero and ten.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
int fill_samples(int *out,int capacity){
  int used=0;
  while(used<capacity && used<1){
    out[used]=used*10;used=used+1;
  }
  return used;
}
void app_main(void) {
  int samples[2];
  int used=fill_samples(samples,2);
  printf("%d %d %d\n",used,samples[0],samples[1]);
}
