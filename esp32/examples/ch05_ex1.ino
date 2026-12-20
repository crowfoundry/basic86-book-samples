// B86-PARTS: lamp
// B86-CIRCUIT: basic
const int lamp_pin = 4;
const int interval_ms = 200;
int flashes = 0;

void setup() {
  pinMode(lamp_pin, OUTPUT);
  Serial.begin(115200);
}

void loop() {
  digitalWrite(lamp_pin, HIGH);
  delay(interval_ms);
  digitalWrite(lamp_pin, LOW);
  delay(interval_ms);
  flashes = flashes + 1;
  Serial.println(flashes);
}
