// B86-PARTS: lamp,lamp7
// TODO: Use separate Lamp objects for GPIO4 and GPIO7. Set the left lamp on and the right lamp off. Each object must keep its own pin and state.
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
  left.set(true);right.set(true);
}

void loop() {

}
