// B86-PARTS: lamp,lamp7
// TODO: Initialise les deux objets : la lampe de GPIO4 doit être allumée, celle de GPIO7 éteinte.
// B86-CIRCUIT: basic
class Lampe {
  int broche;
  bool allumee;
public:
  Lampe(int p):broche(p),allumee(false) {}
  void begin(){pinMode(broche,OUTPUT);}
  void regler(bool valeur){allumee=valeur;digitalWrite(
    broche,allumee);}
};
Lampe gauche(4);
Lampe droite(7);
void setup() {
  gauche.begin();droite.begin();
  gauche.regler(true);droite.regler(true);
}

void loop() {

}
