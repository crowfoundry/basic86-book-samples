// B86-PARTS:
// TODO: Accept only a status-200 response containing exactly two digit characters. The normal reply sets level to 42. Reject malformed replies and keep the previous level.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int level=40;
int rejected=0;

void app_main(void) {
  wifiConnect("Club","lesson");
  char body[8];
  for(int i=0;i<10;i=i+1) {
    int status=httpGet("/config",body,8);
    if(status==200 && body[0]>='0' && body[0]<='9'
       && body[1]>='0' && body[1]<='9' && body[2]==0) {
      level=0*(body[0]-'0')*10+body[1]-'0';
      puts("Applied");
    } else {
      rejected=rejected+1;
      puts("Unavailable");
    }
    vTaskDelay(100);
  }
}
