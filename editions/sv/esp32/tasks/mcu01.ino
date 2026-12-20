// B86-PARTS: lamp
// TODO: Låt den anslutna lysdioden lysa stadigt. Gör GPIO4 till utgång och sätt den HIGH. Kontrollera både lampan och stiftets nivå.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  digitalWrite(4, LOW);
}

void loop() {

}
