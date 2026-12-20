// B86-CIRCUIT: basic
#include <stdio.h>

void app_main(void) {
  FILE *file=fopen("note.txt","w");
  if(file==NULL) {
    puts("Apertura fallita");return;
  }
  int scritti=fwrite("LED pronto\n",1,11,file);
  int chiuso=fclose(file);
  if(scritti!=11 || chiuso!=0) {
    puts("Scrittura fallita");return;
  }
  file=fopen("note.txt","r");
  if(file==NULL) {
    puts("Apertura fallita");return;
  }
  char buffer[16];
  int usati=fread(buffer,1,15,file);
  int errore_lettura=ferror(file);
  chiuso=fclose(file);
  if(usati!=11 || errore_lettura || chiuso!=0) {
    puts("Lettura fallita");return;
  }
  buffer[usati]=0;
  puts(buffer);
}
