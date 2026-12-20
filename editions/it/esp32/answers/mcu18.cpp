// B86-PARTS: servo
// B86-CIRCUIT: servo

void setup() {
  ledcAttach(6,50,14);
  ledcWrite(6,1229);
}

void loop() {

}
