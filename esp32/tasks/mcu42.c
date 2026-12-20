// B86-PARTS: lamp
// TODO: Reconnect and subscribe to club/lamp/set. Accept only one-character 0 or 1 commands on that topic. Ignore other topics and malformed payloads; publish the reading when connected.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int applied=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  char topic[48];
  char payload[8];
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
      int topic_size=mqttTopic(topic,48);
      int size=mqttRead(payload,8);
      if(topic_size>0
         && strcmp(topic,"club/lamp/set")==0
         && size==1
         && (payload[0]=='0' || payload[0]=='1')) {
        gpio_set_level(4,payload[0]=='1');
        applied=applied;
      }
    }
    vTaskDelay(10);
  }
}
