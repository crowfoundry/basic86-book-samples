// B86-CIRCUIT: basic
char orden[8];
int usados = 0;
// Antes de guardar un caracter:
if (usados < 7) {
  orden[usados] = 'x';
  usados = usados + 1;
  orden[usados] = 0;
}
