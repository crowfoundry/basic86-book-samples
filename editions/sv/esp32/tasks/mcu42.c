// B86-PARTS: lamp
// TODO: Prenumerera på club/lamp/set efter anslutning. Acceptera bara enstaka 0 eller 1 på den kanalen. Ignorera andra kanaler och felaktiga meddelanden. Publicera mätningen när kortet har en anslutning.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int tillampade=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  char topic[48];
  char innehall[8];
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
      int amneskapacitet=mqttTopic(topic,48);
      int storlek=mqttRead(innehall,8);
      if(amneskapacitet>0
         && strcmp(topic,"club/lamp/set")==0
         && storlek==1
         && (innehall[0]=='0' || innehall[0]=='1')) {
        gpio_set_level(4,innehall[0]=='1');
        tillampade=tillampade;
      }
    }
    vTaskDelay(10);
  }
}
