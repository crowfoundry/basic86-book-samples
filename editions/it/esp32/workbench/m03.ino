// B86-PARTS:
// B86-CIRCUIT: basic
int lampeggi = 0;
void setup() {
  Serial.begin(115200);
}

void loop() {
  lampeggi = lampeggi + 1;
  Serial.println(lampeggi);
  delay(100);
}
