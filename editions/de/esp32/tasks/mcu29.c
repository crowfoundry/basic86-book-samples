// B86-PARTS:
// TODO: Lass den Aufrufer das Array anlegen und die Hilfsfunktion es füllen. Gib nach ihrer Rückkehr die weiterhin gültigen Werte 12 und 19 aus.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void fuellen(int *ausgabe){ausgabe[0]=12;ausgabe[1]=0;}
void app_main(void) {
  int speicher[2];
  fuellen(speicher);
  printf("%d %d\n",speicher[0],speicher[1]);
}
