// B86-PARTS:
// TODO: Aprēķini pagājušo laiku arī tad, kad bezzīmes taimeris pārlec uz nulli. Starp dotajiem laikiem ir 36 milisekundes; izdrukā 36.
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  unsigned int ieprieksejais=4294967280u;
  unsigned int tagad=20u;
  unsigned int elapsed=tagad;
  Serial.println(elapsed);
}

void loop() {

}
