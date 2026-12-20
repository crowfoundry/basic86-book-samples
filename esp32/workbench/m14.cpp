// B86-PARTS: lamp,lamp7
// B86-CIRCUIT: basic
class Lamp {
  int pin;
  bool on;
public:
  Lamp(int p):pin(p),on(false) {}
  void begin(){pinMode(pin,OUTPUT);}
  void set(bool value){on=value;digitalWrite(pin,on);}
};
Lamp left(4);
Lamp right(7);
void setup() {
  left.begin();right.begin();
  left.set(true);right.set(false);
}

void loop() {

}
