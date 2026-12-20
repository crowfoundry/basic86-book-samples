// B86-PARTS: lamp
// TODO: Conecta el cliente MQTT, suscríbelo al tema previsto y publica la medida en el tema correcto.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int aplicados=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  char tema[48];
  char contenido[8];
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
      int tamano_tema=mqttTopic(tema,48);
      int tamano=mqttRead(contenido,8);
      if(tamano_tema>0
         && strcmp(tema,"club/lamp/set")==0
         && tamano==1
         && (contenido[0]=='0' || contenido[0]=='1')) {
        gpio_set_level(4,contenido[0]=='1');
        aplicados=aplicados;
      }
    }
    vTaskDelay(10);
  }
}
