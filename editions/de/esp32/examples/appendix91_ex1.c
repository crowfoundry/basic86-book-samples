// B86-CIRCUIT: basic
#include <stdio.h>

void app_main(void) {
  FILE *datei=fopen("note.txt","w");
  if(datei==NULL) {
    puts("Öffnen fehlgeschlagen");return;
  }
  int geschrieben=fwrite("Lampe bereit\n",1,13,datei);
  int geschlossen=fclose(datei);
  if(geschrieben!=13 || geschlossen!=0) {
    puts("Schreiben fehlgeschlagen");return;
  }
  datei=fopen("note.txt","r");
  if(datei==NULL) {
    puts("Öffnen fehlgeschlagen");return;
  }
  char puffer[16];
  int belegt=fread(puffer,1,15,datei);
  int lesefehler=ferror(datei);
  geschlossen=fclose(datei);
  if(belegt!=13 || lesefehler || geschlossen!=0) {
    puts("Lesen fehlgeschlagen");return;
  }
  puffer[belegt]=0;
  puts(puffer);
}
