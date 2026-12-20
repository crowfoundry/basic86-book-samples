// B86-PARTS: lamp,button,pot,sensor,display
// TODO: Repair the incomplete handover, then reproduce the instrument result from the complete project: working local lamp, reading 25, saved reading and publication. Keep the OLED sensor and knob bars updated through the reporting task; a missing display must not stop local control.
// B86-CIRCUIT: instrument
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int local_events=0;
int last_pressed=0;
int draw_bar(int page,int width) {
  unsigned char command[4];
  command[0]=0;command[1]=0xB0+page;
  command[2]=0;command[3]=0x12;
  if(i2cWriteBytes(0x3D,command,4)!=0) return 0;
  unsigned char pixels[65];
  pixels[0]=0x40;
  for(int column=0;column<64;column=column+1) {
    pixels[column+1]=column<width ? 0x7E : 0;
  }
  return i2cWriteBytes(0x3C,pixels,65)==0;
}
QueueHandle_t readings;
int threshold=0;
int last_reading=-1;
void sense(void *arg) {
  for(int i=0;i<20;i=i+1) {
    int value=0;
    if(i2cReadRegister(0x48,0,&value)!=0
       || value<0 || value>99) value=-1;
    xQueueSend(readings,&value,0);
    vTaskDelay(50);
  }
  vTaskDelete(NULL);
}
void report(void *arg) {
  for(int i=0;i<100;i=i+1) {
    int value=-1;
    if(xQueueReceive(readings,&value,0)) {
      last_reading=value;
      int knob=adc_read(1);
      threshold=knob*100/4095;
      if(!draw_bar(2,value<0 ? 0 : value*64/100)
         || !draw_bar(4,knob*64/4095)) {
        puts("Display unavailable");
      }
      if(value<0) {
        puts("Unavailable");
      } else {
        printf("%d\n",value);
        if(!preferencesPut("lost",value)) {
          puts("Storage failed");
        }
        if(mqttStatus()) {
          char payload[3];
          payload[0]='0'+value/10;
          payload[1]='0'+value%10;
          payload[2]=0;
          mqttPublish("club/reading",payload);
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
  readings=xQueueCreate(4,sizeof(int));
  xTaskCreatePinnedToCore(sense,"sense",4096,
                          NULL,2,NULL,0);
  xTaskCreatePinnedToCore(report,"report",4096,
                          NULL,1,NULL,1);
  for(int i=0;i<100;i=i+1) {
    int pressed=gpio_get_level(5)==0;
    if(pressed!=last_pressed) {
      local_events=local_events+1;
      last_pressed=pressed;
    }
    gpio_set_level(4,pressed);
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
