// B86-PARTS: lamp
// B86-CIRCUIT: basic
const int lampas_izvads = 4;
const int intervals_ms = 200;
int uzliesmojumi = 0;

void setup() {
  pinMode(lampas_izvads, OUTPUT);
  Serial.begin(115200);
}

void loop() {
  digitalWrite(lampas_izvads, HIGH);
  delay(intervals_ms);
  digitalWrite(lampas_izvads, LOW);
  delay(intervals_ms);
  uzliesmojumi = uzliesmojumi + 1;
  Serial.println(uzliesmojumi);
}
