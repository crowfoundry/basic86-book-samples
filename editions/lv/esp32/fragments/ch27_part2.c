// B86-CIRCUIT: basic
unsigned int DERIGS = 1u << 0;
unsigned int NOSPIESTS = 1u << 1;
unsigned int BRIDINAJUMS = 1u << 2;
unsigned int karodzini = DERIGS | NOSPIESTS;
bool ir_bridinajums = (karodzini & BRIDINAJUMS) != 0;
