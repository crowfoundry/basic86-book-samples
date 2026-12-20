// B86-CIRCUIT: basic
unsigned int VALIDO = 1u << 0;
unsigned int PULSADO = 1u << 1;
unsigned int AVISO = 1u << 2;
unsigned int banderas = VALIDO | PULSADO;
bool hay_aviso = (banderas & AVISO) != 0;
