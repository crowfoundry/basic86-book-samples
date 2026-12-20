// B86-PARTS: lamp
// B86-CIRCUIT: basic
const int lampen_pin = 4;
const int intervall_ms = 200;
int blitze = 0;

void setup() {
  pinMode(lampen_pin, OUTPUT);
  Serial.begin(115200);
}

void loop() {
  digitalWrite(lampen_pin, HIGH);
  delay(intervall_ms);
  digitalWrite(lampen_pin, LOW);
  delay(intervall_ms);
  blitze = blitze + 1;
  Serial.println(blitze);
}
