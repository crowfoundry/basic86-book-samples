// B86-CIRCUIT: basic
unsigned int VALIDE = 1u << 0;
unsigned int APPUYE = 1u << 1;
unsigned int ALERTE = 1u << 2;
unsigned int indicateurs = VALIDE | APPUYE;
bool alerte = (indicateurs & ALERTE) != 0;
