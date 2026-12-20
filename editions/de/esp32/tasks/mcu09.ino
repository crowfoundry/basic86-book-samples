// B86-PARTS: lamp
// TODO: Lies die seriellen Zeichen 0 und 1: 0 schaltet aus, 1 ein. Ignoriere Zeilenenden. Der Test sendet 0, Zeilenende, 1, Zeilenende; am Ende muss die LED an sein.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4,OUTPUT);
  Serial.begin(115200);
}

void loop() {
  if (Serial.available()>0) {
    int zeichen=Serial.read();
    if(zeichen=='2') digitalWrite(4,HIGH);
    if(zeichen=='0') digitalWrite(4,LOW);
  }
  delay(1);
}
