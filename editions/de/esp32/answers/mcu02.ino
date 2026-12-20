// B86-PARTS: lamp
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  Serial.begin(115200);
  Serial.println("Willkommen");
  digitalWrite(4, HIGH);
}

void loop() {

}
