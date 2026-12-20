// B86-CIRCUIT: basic
#include <stdio.h>

void app_main(void) {
  FILE *fichier=fopen("note.txt","w");
  if(fichier==NULL) {
    puts("Ouverture impossible");return;
  }
  int ecrits=fwrite("Lampe active\n",1,13,fichier);
  int ferme=fclose(fichier);
  if(ecrits!=13 || ferme!=0) {
    puts("Échec de l’écriture");return;
  }
  fichier=fopen("note.txt","r");
  if(fichier==NULL) {
    puts("Ouverture impossible");return;
  }
  char tampon[16];
  int utilises=fread(tampon,1,15,fichier);
  int erreur_lecture=ferror(fichier);
  ferme=fclose(fichier);
  if(utilises!=13 || erreur_lecture || ferme!=0) {
    puts("Échec de la lecture");return;
  }
  tampon[utilises]=0;
  puts(tampon);
}
