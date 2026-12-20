// B86-CIRCUIT: basic
#include <stdio.h>

void app_main(void) {
  FILE *fil=fopen("note.txt","w");
  if(fil==NULL) {
    puts("Kunde inte öppna");return;
  }
  int skrivna=fwrite("Lampa klar\n",1,11,fil);
  int stangd=fclose(fil);
  if(skrivna!=11 || stangd!=0) {
    puts("Kunde inte skriva");return;
  }
  fil=fopen("note.txt","r");
  if(fil==NULL) {
    puts("Kunde inte öppna");return;
  }
  char buffert[16];
  int anvanda=fread(buffert,1,15,fil);
  int lasfel=ferror(fil);
  stangd=fclose(fil);
  if(anvanda!=11 || lasfel || stangd!=0) {
    puts("Kunde inte läsa");return;
  }
  buffert[anvanda]=0;
  puts(buffert);
}
