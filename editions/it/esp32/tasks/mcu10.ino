// B86-PARTS: lamp,button
// TODO: Fai seguire al LED il pulsante e continua a contare gli intervalli del timer. Alla fine della verifica il pulsante è premuto, il LED è acceso e il contatore è arrivato almeno a cinque.
// B86-CIRCUIT: basic
unsigned long precedente=0;
int battiti=0;
void setup() {
  pinMode(4,OUTPUT);
  pinMode(5,INPUT_PULLUP);
}

void loop() {
  unsigned long adesso=millis();
  if(adesso-precedente>=100) {
    precedente=adesso; battiti=battiti;
  }
  digitalWrite(4,digitalRead(5)==LOW);
  delay(1);
}
