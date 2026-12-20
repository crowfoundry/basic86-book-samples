// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int limenis=40;
int noraidits=0;

void app_main(void) {
  wifiConnect("Club","lesson");
  char saturs[8];
  for(int i=0;i<10;i=i+1) {
    int statuss=httpGet("/config",saturs,8);
    if(statuss==200 && saturs[0]>='0' && saturs[0]<='9'
       && saturs[1]>='0' && saturs[1]<='9' &&
         saturs[2]==0) {
      limenis=(saturs[0]-'0')*10+saturs[1]-'0';
      puts("Iestatīts");
    } else {
      noraidits=noraidits+1;
      puts("Nav pieejams");
    }
    vTaskDelay(100);
  }
}
