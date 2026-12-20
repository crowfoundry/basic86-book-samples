// B86-PARTS: lamp,lamp7
// B86-CIRCUIT: basic
class Lampara {
  int pin;
  bool encendida;
public:
  Lampara(int p):pin(p),encendida(false) {}
  void begin(){pinMode(pin,OUTPUT);}
  void fijar(bool valor){encendida=valor;digitalWrite(
    pin,encendida);}
};
Lampara izquierda(4);
Lampara derecha(7);
void setup() {
  izquierda.begin();derecha.begin();
  izquierda.fijar(true);derecha.fijar(false);
}

void loop() {

}
