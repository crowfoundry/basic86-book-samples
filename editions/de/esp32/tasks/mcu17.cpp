// B86-PARTS: lamp,lamp7
// TODO: Verwende getrennte Lampenobjekte für GPIO4 und GPIO7. Schalte links ein und rechts aus. Jedes Objekt braucht seinen eigenen Pin und Zustand.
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
  links.setzen(true);rechts.setzen(true);
}

void loop() {

}
