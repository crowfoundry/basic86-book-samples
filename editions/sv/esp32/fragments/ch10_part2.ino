// B86-CIRCUIT: basic
char kommando[8];
int anvanda = 0;
// Innan ett tecken lagras:
if (anvanda < 7) {
  kommando[anvanda] = 'x';
  anvanda = anvanda + 1;
  kommando[anvanda] = 0;
}
