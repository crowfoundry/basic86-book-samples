// B86-CIRCUIT: basic
unsigned int VALID = 1u << 0;
unsigned int PRESSED = 1u << 1;
unsigned int WARNING = 1u << 2;
unsigned int flags = VALID | PRESSED;
bool has_warning = (flags & WARNING) != 0;
