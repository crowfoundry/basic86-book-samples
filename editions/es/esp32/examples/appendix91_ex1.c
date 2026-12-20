// B86-CIRCUIT: basic
#include <stdio.h>

void app_main(void) {
  FILE *archivo=fopen("note.txt","w");
  if(archivo==NULL) {
    puts("Error al abrir");return;
  }
  int escritos=fwrite("Luz lista\n",1,10,archivo);
  int cerrado=fclose(archivo);
  if(escritos!=10 || cerrado!=0) {
    puts("Error al escribir");return;
  }
  archivo=fopen("note.txt","r");
  if(archivo==NULL) {
    puts("Error al abrir");return;
  }
  char bufer[16];
  int usados=fread(bufer,1,15,archivo);
  int error_lectura=ferror(archivo);
  cerrado=fclose(archivo);
  if(usados!=10 || error_lectura || cerrado!=0) {
    puts("Error al leer");return;
  }
  bufer[usados]=0;
  puts(bufer);
}
