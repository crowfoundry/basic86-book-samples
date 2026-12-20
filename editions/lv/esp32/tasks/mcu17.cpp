// B86-PARTS: lamp,lamp7
// TODO: Lieto atsevišķus lampas objektus GPIO4 un GPIO7. Ieslēdz kreiso, izslēdz labo. Katram objektam jāglabā savs izvads un stāvoklis.
// B86-CIRCUIT: basic
class Lampa {
  int izvads;
  bool ieslegta;
public:
  Lampa(int p):izvads(p),ieslegta(false) {}
  void begin(){pinMode(izvads,OUTPUT);}
  void iestatit(bool vertiba){ieslegta=vertiba;
    digitalWrite(izvads,ieslegta);}
};
Lampa kreisa(4);
Lampa laba(7);
void setup() {
  kreisa.begin();laba.begin();
  kreisa.iestatit(true);laba.iestatit(true);
}

void loop() {

}
