// B86-PARTS: lamp
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int iestatits=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  char tema[48];
  char saturs[8];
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
      int temas_garums=mqttTopic(tema,48);
      int izmers=mqttRead(saturs,8);
      if(temas_garums>0
         && strcmp(tema,"club/lamp/set")==0
         && izmers==1
         && (saturs[0]=='0' || saturs[0]=='1')) {
        gpio_set_level(4,saturs[0]=='1');
        iestatits=iestatits+1;
      }
    }
    vTaskDelay(10);
  }
}
