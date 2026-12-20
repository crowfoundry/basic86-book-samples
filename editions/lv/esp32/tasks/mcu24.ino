// B86-PARTS: lamp,button
// TODO: Izlabo pogas salīdzinājumu. Nospiežot pogu, GPIO5 rāda LOW, GPIO4 rāda HIGH un diode deg. Pārbaudi ievadi, izvadu un diodi šādā secībā.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
}

void loop() {
  digitalWrite(4, digitalRead(5) == HIGH);
  delay(5);
}
