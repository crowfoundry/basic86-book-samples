// B86-PARTS: lamp
// TODO: Muestra Bienvenido una sola vez al arrancar y deja encendida la lámpara.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  Serial.begin(115200);
  // TODO
  digitalWrite(4, HIGH);
}

void loop() {

}
