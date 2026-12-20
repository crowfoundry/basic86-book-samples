// B86-CIRCUIT: basic
char command[8];
int used = 0;
// Before storing one character:
if (used < 7) {
  command[used] = 'x';
  used = used + 1;
  command[used] = 0;
}
