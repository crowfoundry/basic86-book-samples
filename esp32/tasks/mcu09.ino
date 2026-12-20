// B86-PARTS: lamp
// TODO: Read serial commands 0 and 1. Turn the LED off for 0 and on for 1; ignore newline characters. Test sends 0, newline, 1, newline, so the final lamp state is on.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4,OUTPUT);
  Serial.begin(115200);
}

void loop() {
  if (Serial.available()>0) {
    int ch=Serial.read();
    if(ch=='2') digitalWrite(4,HIGH);
    if(ch=='0') digitalWrite(4,LOW);
  }
  delay(1);
}
