// B86-PARTS: lamp,lamp7
// B86-CIRCUIT: basic
class Lampada {
  int pin;
  bool acceso;
public:
  Lampada(int p):pin(p),acceso(false) {}
  void begin(){pinMode(pin,OUTPUT);}
  void imposta(bool valore){acceso=valore;digitalWrite(
    pin,acceso);}
};
Lampada sinistra(4);
Lampada destra(7);
void setup() {
  sinistra.begin();destra.begin();
  sinistra.imposta(true);destra.imposta(false);
}

void loop() {

}
