// B86-PARTS: lamp
// B86-CIRCUIT: basic
const int pin_lampada = 4;
const int intervallo_ms = 200;
int lampeggi = 0;

void setup() {
  pinMode(pin_lampada, OUTPUT);
  Serial.begin(115200);
}

void loop() {
  digitalWrite(pin_lampada, HIGH);
  delay(intervallo_ms);
  digitalWrite(pin_lampada, LOW);
  delay(intervallo_ms);
  lampeggi = lampeggi + 1;
  Serial.println(lampeggi);
}
