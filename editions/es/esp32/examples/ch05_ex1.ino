// B86-PARTS: lamp
// B86-CIRCUIT: basic
const int pin_lampara = 4;
const int intervalo_ms = 200;
int destellos = 0;

void setup() {
  pinMode(pin_lampara, OUTPUT);
  Serial.begin(115200);
}

void loop() {
  digitalWrite(pin_lampara, HIGH);
  delay(intervalo_ms);
  digitalWrite(pin_lampara, LOW);
  delay(intervalo_ms);
  destellos = destellos + 1;
  Serial.println(destellos);
}
