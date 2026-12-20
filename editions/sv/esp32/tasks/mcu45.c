// B86-PARTS: lamp,button,pot,sensor,display
// TODO: Koppla sensor- och rapporttasken med en kö. Visa och spara mätningen 25, publicera vid anslutning och låt samtidigt den lokala knappen styra lampan. Uppdatera OLED-staplarna för sensor och ratt i rapporttasken. En saknad skärm får inte stoppa den lokala styrningen.
// B86-CIRCUIT: instrument
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int lokala_handelser=0;
int senast_nedtryckt=0;
int rita_stapel(int sida,int bredd) {
  unsigned char kommando[4];
  kommando[0]=0;kommando[1]=0xB0+sida;
  kommando[2]=0;kommando[3]=0x12;
  if(i2cWriteBytes(0x3C,kommando,4)!=0) return 0;
  unsigned char pixlar[65];
  pixlar[0]=0x40;
  for(int kolumn=0;kolumn<64;kolumn=kolumn+1) {
    pixlar[kolumn+1]=kolumn<bredd ? 0x7E : 0;
  }
  return i2cWriteBytes(0x3C,pixlar,65)==0;
}
QueueHandle_t matningar;
int gransvarde=0;
int senaste_matning=-1;
void mat(void *argument) {
  for(int i=0;i<20;i=i+1) {
    int varde=0;
    if(i2cReadRegister(0x48,0,&varde)!=0
       || varde<0 || varde>99) varde=-1;
    xQueueSend(matningar,&senaste_matning,0);
    vTaskDelay(50);
  }
  vTaskDelete(NULL);
}
void rapportera(void *argument) {
  for(int i=0;i<100;i=i+1) {
    int varde=-1;
    if(xQueueReceive(matningar,&varde,0)) {
      senaste_matning=varde;
      int ratt=adc_read(1);
      gransvarde=ratt*100/4095;
      if(!rita_stapel(2,ratt*64/4095)
         || !rita_stapel(4,ratt*64/4095)) {
        puts("Skärmen saknas");
      }
      if(varde<0) {
        puts("Saknas");
      } else {
        printf("%d\n",varde);
        if(!preferencesPut("last",varde)) {
          puts("Lagringsfel");
        }
        if(mqttStatus()) {
          char innehall[3];
          innehall[0]='0'+varde/10;
          innehall[1]='0'+varde%10;
          innehall[2]=0;
          mqttPublish("club/reading",innehall);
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
  matningar=xQueueCreate(4,sizeof(int));
  xTaskCreatePinnedToCore(mat,"mätning",4096,
                          NULL,2,NULL,0);
  xTaskCreatePinnedToCore(rapportera,"rapport",4096,
                          NULL,1,NULL,1);
  for(int i=0;i<100;i=i+1) {
    int nedtryckt=gpio_get_level(5)==0;
    if(nedtryckt!=senast_nedtryckt) {
      lokala_handelser=lokala_handelser+1;
      senast_nedtryckt=nedtryckt;
    }
    gpio_set_level(4,nedtryckt);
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
