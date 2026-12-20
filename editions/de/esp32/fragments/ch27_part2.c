// B86-CIRCUIT: basic
unsigned int GUELTIG = 1u << 0;
unsigned int GEDRUECKT = 1u << 1;
unsigned int WARNUNG = 1u << 2;
unsigned int merkmale = GUELTIG | GEDRUECKT;
bool mit_warnung = (merkmale & WARNUNG) != 0;
