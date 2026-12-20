// B86-PARTS: lamp,button,pot,sensor,display
// TODO: Savieno sensora un ziņošanas uzdevumu ar rindu. Parādi un saglabā mērījumu 25, publicē to savienojuma laikā un vienlaikus ļauj vietējai pogai vadīt lampu. Ziņošanas uzdevumā atjauno OLED sensora un regulatora joslas. Trūkstošs displejs nedrīkst apturēt vietējo vadību.
// B86-CIRCUIT: instrument
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int vietejie_notikumi=0;
int pedejais_nospiests=0;
int zimet_joslu(int lapa,int platums) {
  unsigned char komanda[4];
  komanda[0]=0;komanda[1]=0xB0+lapa;
  komanda[2]=0;komanda[3]=0x12;
  if(i2cWriteBytes(0x3C,komanda,4)!=0) return 0;
  unsigned char pikseli[65];
  pikseli[0]=0x40;
  for(int kolonna=0;kolonna<64;kolonna=kolonna+1) {
    pikseli[kolonna+1]=kolonna<platums ? 0x7E : 0;
  }
  return i2cWriteBytes(0x3C,pikseli,65)==0;
}
QueueHandle_t merijumi;
int slieksnis=0;
int pedejais_merijums=-1;
void merit(void *arguments) {
  for(int i=0;i<20;i=i+1) {
    int vertiba=0;
    if(i2cReadRegister(0x48,0,&vertiba)!=0
       || vertiba<0 || vertiba>99) vertiba=-1;
    xQueueSend(merijumi,&pedejais_merijums,0);
    vTaskDelay(50);
  }
  vTaskDelete(NULL);
}
void zinot(void *arguments) {
  for(int i=0;i<100;i=i+1) {
    int vertiba=-1;
    if(xQueueReceive(merijumi,&vertiba,0)) {
      pedejais_merijums=vertiba;
      int regulators=adc_read(1);
      slieksnis=regulators*100/4095;
      if(!zimet_joslu(2,regulators*64/4095)
         || !zimet_joslu(4,regulators*64/4095)) {
        puts("Displejs nav pieejams");
      }
      if(vertiba<0) {
        puts("Nav pieejams");
      } else {
        printf("%d\n",vertiba);
        if(!preferencesPut("last",vertiba)) {
          puts("Glabātuves kļūme");
        }
        if(mqttStatus()) {
          char saturs[3];
          saturs[0]='0'+vertiba/10;
          saturs[1]='0'+vertiba%10;
          saturs[2]=0;
          mqttPublish("club/reading",saturs);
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
  merijumi=xQueueCreate(4,sizeof(int));
  xTaskCreatePinnedToCore(merit,"mērīšana",4096,
                          NULL,2,NULL,0);
  xTaskCreatePinnedToCore(zinot,"ziņošana",4096,
                          NULL,1,NULL,1);
  for(int i=0;i<100;i=i+1) {
    int nospiests=gpio_get_level(5)==0;
    if(nospiests!=pedejais_nospiests) {
      vietejie_notikumi=vietejie_notikumi+1;
      pedejais_nospiests=nospiests;
    }
    gpio_set_level(4,nospiests);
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
