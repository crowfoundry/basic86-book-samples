// B86-CIRCUIT: basic
char commande[8];
int utilises = 0;
// Avant de ranger un caractère :
if (utilises < 7) {
  commande[utilises] = 'x';
  utilises = utilises + 1;
  commande[utilises] = 0;
}
