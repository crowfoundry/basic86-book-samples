// B86-CIRCUIT: basic
#include <stdio.h>

void app_main(void) {
  FILE *file=fopen("note.txt","w");
  if(file==NULL) {
    puts("Open failed");return;
  }
  int written=fwrite("Lamp ready\n",1,11,file);
  int closed=fclose(file);
  if(written!=11 || closed!=0) {
    puts("Write failed");return;
  }
  file=fopen("note.txt","r");
  if(file==NULL) {
    puts("Open failed");return;
  }
  char buffer[16];
  int used=fread(buffer,1,15,file);
  int read_error=ferror(file);
  closed=fclose(file);
  if(used!=11 || read_error || closed!=0) {
    puts("Read failed");return;
  }
  buffer[used]=0;
  puts(buffer);
}
