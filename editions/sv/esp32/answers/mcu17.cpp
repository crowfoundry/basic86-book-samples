// B86-PARTS: lamp,lamp7
// B86-CIRCUIT: basic
class Lampa {
  int pin;
  bool tand;
public:
  Lampa(int p):pin(p),tand(false) {}
  void begin(){pinMode(pin,OUTPUT);}
  void stall_in(bool varde){tand=varde;digitalWrite(
    pin,tand);}
};
Lampa vanster(4);
Lampa hoger(7);
void setup() {
  vanster.begin();hoger.begin();
  vanster.stall_in(true);hoger.stall_in(false);
}

void loop() {

}
