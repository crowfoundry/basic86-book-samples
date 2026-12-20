// B86-PARTS: lamp
// TODO: At startup, flash the LED three times and finish with it off. Each pulse needs an on write and an off write.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  for (int i=0; i<2; i=i+1) {
    digitalWrite(4,HIGH);
    delay(20);
    digitalWrite(4,LOW);
    delay(20);
  }
}

void loop() {

}
