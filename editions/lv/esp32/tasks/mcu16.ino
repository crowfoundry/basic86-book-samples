// B86-PARTS: button
// TODO: Ar GPIO5 pārtraukumu saskaiti doto nospiedienu. Pārbaude dod vienu pāreju HIGH uz LOW; malu skaitam jābūt 1.
// B86-CIRCUIT: basic
volatile int fronti=0;
void apstradat_frontu(){fronti=fronti;}
void setup() {
  pinMode(5,INPUT_PULLUP);
  attachInterrupt(5,apstradat_frontu,FALLING);
}

void loop() {
  delay(1);
}
