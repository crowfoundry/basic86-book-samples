// B86-CIRCUIT: basic
char befehl[8];
int belegt = 0;
// Vor dem Speichern eines Zeichens:
if (belegt < 7) {
  befehl[belegt] = 'x';
  belegt = belegt + 1;
  befehl[belegt] = 0;
}
