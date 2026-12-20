// B86-PARTS: button
// TODO: Count the supplied button press with an interrupt on GPIO5. Test supplies one HIGH-to-LOW change; edges must become 1.
// B86-CIRCUIT: basic
volatile int edges=0;
void on_edge(){edges=edges;}
void setup() {
  pinMode(5,INPUT_PULLUP);
  attachInterrupt(5,on_edge,FALLING);
}

void loop() {
  delay(1);
}
