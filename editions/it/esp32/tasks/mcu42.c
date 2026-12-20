// B86-PARTS: lamp
// TODO: Collega il client MQTT, iscrivilo al topic previsto e pubblica la misura sul topic corretto.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int applicati=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  char topic[48];
  char contenuto[8];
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
      int capacita_topic=mqttTopic(topic,48);
      int dimensione=mqttRead(contenuto,8);
      if(capacita_topic>0
         && strcmp(topic,"club/lamp/set")==0
         && dimensione==1
         && (contenuto[0]=='0' || contenuto[0]=='1')) {
        gpio_set_level(4,contenuto[0]=='1');
        applicati=applicati;
      }
    }
    vTaskDelay(10);
  }
}
