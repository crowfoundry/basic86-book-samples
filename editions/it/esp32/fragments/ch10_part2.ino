// B86-CIRCUIT: basic
char comando[8];
int usati = 0;
// Prima di memorizzare un carattere:
if (usati < 7) {
  comando[usati] = 'x';
  usati = usati + 1;
  comando[usati] = 0;
}
