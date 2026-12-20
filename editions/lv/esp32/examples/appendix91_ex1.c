// B86-CIRCUIT: basic
#include <stdio.h>

void app_main(void) {
  FILE *fails=fopen("note.txt","w");
  if(fails==NULL) {
    puts("Atvērt neizdevās");return;
  }
  int ierakstits=fwrite("Lampa gatava\n",1,13,fails);
  int aizverts=fclose(fails);
  if(ierakstits!=13 || aizverts!=0) {
    puts("Ierakstīt neizdevās");return;
  }
  fails=fopen("note.txt","r");
  if(fails==NULL) {
    puts("Atvērt neizdevās");return;
  }
  char buferis[16];
  int aiznemts=fread(buferis,1,15,fails);
  int lasisanas_kluda=ferror(fails);
  aizverts=fclose(fails);
  if(aiznemts!=13 || lasisanas_kluda || aizverts!=0) {
    puts("Nolasīt neizdevās");return;
  }
  buferis[aiznemts]=0;
  puts(buferis);
}
