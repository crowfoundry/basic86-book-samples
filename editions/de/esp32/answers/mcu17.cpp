// B86-PARTS: lamp,lamp7
// B86-CIRCUIT: basic
class Lampe {
  int anschluss;
  bool an;
public:
  Lampe(int p):anschluss(p),an(false) {}
  void begin(){pinMode(anschluss,OUTPUT);}
  void setzen(bool wert){an=wert;digitalWrite(
    anschluss,an);}
};
Lampe links(4);
Lampe rechts(7);
void setup() {
  links.begin();rechts.begin();
  links.setzen(true);rechts.setzen(false);
}

void loop() {

}
