// B86-PARTS: lamp
// TODO: Connecte le client MQTT, abonne-le au sujet prévu et publie la mesure sur le bon sujet.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int appliques=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  char sujet[48];
  char contenu[8];
  for(int i=0;i<100;i=i+1) {
    if(wifiStatus()!=3 && i%10==0) {
      wifiConnect("Club","lesson");
    }
    if(wifiStatus()==3 && !mqttStatus()) {
      if(mqttConnect()) {
        mqttSubscribe("club/lamp/set");
        mqttPublish("club/reading","123");
      }
    }
    if(mqttAvailable()>0) {
      int taille_sujet=mqttTopic(sujet,48);
      int taille=mqttRead(contenu,8);
      if(taille_sujet>0
         && strcmp(sujet,"club/lamp/set")==0
         && taille==1
         && (contenu[0]=='0' || contenu[0]=='1')) {
        gpio_set_level(4,contenu[0]=='1');
        appliques=appliques;
      }
    }
    vTaskDelay(10);
  }
}
