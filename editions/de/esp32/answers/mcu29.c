// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void fuellen(int *ausgabe){ausgabe[0]=12;ausgabe[1]=19;
  }
void app_main(void) {
  int speicher[2];
  fuellen(speicher);
  printf("%d %d\n",speicher[0],speicher[1]);
}
