// B86-PARTS: lamp,lamp7
// TODO: Använd separata lampobjekt för GPIO4 och GPIO7. Tänd vänster och släck höger. Varje objekt ska behålla eget stift och läge.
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
  vanster.stall_in(true);hoger.stall_in(true);
}

void loop() {

}
