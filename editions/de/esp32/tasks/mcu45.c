// B86-PARTS: lamp,button,pot,sensor,display
// TODO: Verbinde Sensor- und Ausgabetask durch eine Queue. Zeige und speichere Messwert 25, veröffentliche ihn bei Verbindung und lass zugleich den lokalen Taster die Lampe steuern. Aktualisiere die OLED-Balken für Sensor und Regler in der Berichtstask. Ein fehlendes Display darf die lokale Bedienung nicht anhalten.
// B86-CIRCUIT: instrument
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int bedienereignisse=0;
int zuletzt_gedrueckt=0;
int balken_zeichnen(int seite,int breite) {
  unsigned char befehl[4];
  befehl[0]=0;befehl[1]=0xB0+seite;
  befehl[2]=0;befehl[3]=0x12;
  if(i2cWriteBytes(0x3C,befehl,4)!=0) return 0;
  unsigned char pixel[65];
  pixel[0]=0x40;
  for(int spalte=0;spalte<64;spalte=spalte+1) {
    pixel[spalte+1]=spalte<breite ? 0x7E : 0;
  }
  return i2cWriteBytes(0x3C,pixel,65)==0;
}
QueueHandle_t messungen;
int schwelle=0;
int letzter_messwert=-1;
void messen(void *argument) {
  for(int i=0;i<20;i=i+1) {
    int wert=0;
    if(i2cReadRegister(0x48,0,&wert)!=0
       || wert<0 || wert>99) wert=-1;
    xQueueSend(messungen,&letzter_messwert,0);
    vTaskDelay(50);
  }
  vTaskDelete(NULL);
}
void berichten(void *argument) {
  for(int i=0;i<100;i=i+1) {
    int wert=-1;
    if(xQueueReceive(messungen,&wert,0)) {
      letzter_messwert=wert;
      int regler=adc_read(1);
      schwelle=regler*100/4095;
      if(!balken_zeichnen(2,regler*64/4095)
         || !balken_zeichnen(4,regler*64/4095)) {
        puts("Display nicht verfügbar");
      }
      if(wert<0) {
        puts("Nicht verfügbar");
      } else {
        printf("%d\n",wert);
        if(!preferencesPut("last",wert)) {
          puts("Speicherfehler");
        }
        if(mqttStatus()) {
          char nutzdaten[3];
          nutzdaten[0]='0'+wert/10;
          nutzdaten[1]='0'+wert%10;
          nutzdaten[2]=0;
          mqttPublish("club/reading",nutzdaten);
        }
      }
    }
    vTaskDelay(10);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  gpio_set_direction(5,GPIO_MODE_INPUT);
  gpio_set_pull_mode(5,GPIO_PULLUP_ONLY);
  messungen=xQueueCreate(4,sizeof(int));
  xTaskCreatePinnedToCore(messen,"messung",4096,
                          NULL,2,NULL,0);
  xTaskCreatePinnedToCore(berichten,"bericht",4096,
                          NULL,1,NULL,1);
  for(int i=0;i<100;i=i+1) {
    int gedrueckt=gpio_get_level(5)==0;
    if(gedrueckt!=zuletzt_gedrueckt) {
      bedienereignisse=bedienereignisse+1;
      zuletzt_gedrueckt=gedrueckt;
    }
    gpio_set_level(4,gedrueckt);
    if(wifiStatus()!=3 && i%10==0) {
      wifiConnect("Club","lesson");
    }
    if(wifiStatus()==3 && !mqttStatus()) {
      if(mqttConnect()) {
        mqttSubscribe("club/lamp/set");
      }
    }
    vTaskDelay(10);
  }

}
