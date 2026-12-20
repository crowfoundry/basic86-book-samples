// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void aizpildit(int *izvade){izvade[0]=12;izvade[1]=19;}
void app_main(void) {
  int glabatuve[2];
  aizpildit(glabatuve);
  printf("%d %d\n",glabatuve[0],glabatuve[1]);
}
