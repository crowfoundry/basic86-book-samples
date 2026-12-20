// B86-PARTS: lamp,lamp7
// TODO: Inicializa ambos objetos: la lámpara de GPIO4 debe estar encendida y la de GPIO7 apagada.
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
  izquierda.fijar(true);derecha.fijar(true);
}

void loop() {

}
