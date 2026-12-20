// B86-PARTS:
// TODO: Calculate elapsed time across the unsigned counter wrapping back to zero. The supplied old and new times are 36 milliseconds apart; print 36.
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  unsigned int previous=4294967280u;
  unsigned int now=20u;
  unsigned int elapsed=now;
  Serial.println(elapsed);
}

void loop() {

}
