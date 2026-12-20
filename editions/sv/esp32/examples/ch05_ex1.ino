// B86-PARTS: lamp
// B86-CIRCUIT: basic
const int lampstift = 4;
const int intervall_ms = 200;
int blinkningar = 0;

void setup() {
  pinMode(lampstift, OUTPUT);
  Serial.begin(115200);
}

void loop() {
  digitalWrite(lampstift, HIGH);
  delay(intervall_ms);
  digitalWrite(lampstift, LOW);
  delay(intervall_ms);
  blinkningar = blinkningar + 1;
  Serial.println(blinkningar);
}
