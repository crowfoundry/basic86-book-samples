// B86-PARTS:
// TODO: Fyll anroparens array med två element utan att gå utanför. Returnera använt antal och skriv 2 0 10: två element med noll och tio.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
int fyll_prover(int *ut,int kapacitet){
  int anvanda=0;
  while(anvanda<kapacitet && anvanda<1){
    ut[anvanda]=anvanda*10;anvanda=anvanda+1;
  }
  return anvanda;
}
void app_main(void) {
  int prover[2];
  int anvanda=fyll_prover(prover,2);
  printf("%d %d %d\n",anvanda,prover[0],prover[1]);
}
