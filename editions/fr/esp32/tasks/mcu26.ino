// B86-PARTS: lamp,button,pot,sensor,display
// TODO: Affiche la mesure du capteur sur la barre supérieure de l’OLED et le seuil de la molette en dessous. Allume la lampe si la mesure atteint ce seuil ou si le bouton est appuyé. Garde les commandes réactives pendant le rafraîchissement de l’écran toutes les 100 millisecondes.
// B86-CIRCUIT: instrument
unsigned long date_lecture=0;
int mesure=0;
int seuil=0;
int mesure_capteur=0;
void dessiner_barre(int page,int largeur) {
  Wire.beginTransmission(0x3C);
  Wire.write(0);Wire.write(0xB0+page);
  Wire.write(0);Wire.write(0x12);
  Wire.endTransmission();
  Wire.beginTransmission(0x3C);
  Wire.write(0x40);
  for(int colonne=0;colonne<64;colonne=colonne+1) {
    Wire.write(colonne<largeur ? 0x7E : 0);
  }
  Wire.endTransmission();
}

void setup() {
  pinMode(4,OUTPUT);
  pinMode(5,INPUT_PULLUP);
  Serial.begin(115200);
  Wire.begin(8,9);
}

void loop() {
  unsigned long maintenant=millis();
  if(maintenant-date_lecture>=100) {
    date_lecture=maintenant;
    mesure=0;
    seuil=mesure*100/4095;
    Wire.beginTransmission(0x48);
    Wire.write(0);
    Wire.endTransmission();
    Wire.requestFrom(0x48,1);
    mesure_capteur=Wire.read();
    Serial.println(mesure);
    dessiner_barre(2,mesure_capteur*64/100);
    dessiner_barre(4,mesure*64/4095);
  }
  bool appuye=digitalRead(5)==LOW;
  digitalWrite(4,appuye || mesure_capteur>=seuil);
  delay(1);
}
