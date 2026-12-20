// B86-PARTS: lamp
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int uebernommen=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  char thema[48];
  char nutzdaten[8];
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
      int themenlaenge=mqttTopic(thema,48);
      int groesse=mqttRead(nutzdaten,8);
      if(themenlaenge>0
         && strcmp(thema,"club/lamp/set")==0
         && groesse==1
         && (nutzdaten[0]=='0' || nutzdaten[0]=='1')) {
        gpio_set_level(4,nutzdaten[0]=='1');
        uebernommen=uebernommen+1;
      }
    }
    vTaskDelay(10);
  }
}
