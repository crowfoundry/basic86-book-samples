// B86-PARTS: lamp,button,pot,sensor,display
// TODO: Show the sensor on the upper OLED bar and the knob threshold below it. Light the lamp when the sensor meets that threshold or the button is pressed. Keep the controls responsive while the screen refreshes every 100 milliseconds.
// B86-CIRCUIT: instrument
unsigned long sampled=0;
int reading=0;
int threshold=0;
int sensor=0;
void draw_bar(int page,int width) {
  Wire.beginTransmission(0x3C);
  Wire.write(0);Wire.write(0xB0+page);
  Wire.write(0);Wire.write(0x12);
  Wire.endTransmission();
  Wire.beginTransmission(0x3C);
  Wire.write(0x40);
  for(int column=0;column<64;column=column+1) {
    Wire.write(column<width ? 0x7E : 0);
  }
  Wire.endTransmission();
}

void setup() {
  pinMode(4,OUTPUT);
  pinMode(5,INPUT_PULLUP);
  Serial.begin(115200);
  Wire.begin(8,9);
}

void loop() {
  unsigned long now=millis();
  if(now-sampled>=100) {
    sampled=now;
    reading=0;
    threshold=reading*100/4095;
    Wire.beginTransmission(0x48);
    Wire.write(0);
    Wire.endTransmission();
    Wire.requestFrom(0x48,1);
    sensor=Wire.read();
    Serial.println(reading);
    draw_bar(2,sensor*64/100);
    draw_bar(4,reading*64/4095);
  }
  bool pressed=digitalRead(5)==LOW;
  digitalWrite(4,pressed || sensor>=threshold);
  delay(1);
}
