// B86-PARTS: button
// B86-CIRCUIT: basic
volatile int edges=0;
void on_edge(){edges=edges+1;}
void setup() {
  pinMode(5,INPUT_PULLUP);
  attachInterrupt(5,on_edge,FALLING);
}

void loop() {
  delay(1);
}
