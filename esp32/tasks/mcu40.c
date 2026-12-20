// B86-PARTS: lamp,button
// TODO: Keep the LED following the button while the virtual Wi-Fi disappears and returns. Retry connection without blocking local input; the main test includes three button state changes.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int local_events=0;
int last_pressed=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  gpio_set_direction(5,GPIO_MODE_INPUT);
  gpio_set_pull_mode(5,GPIO_PULLUP_ONLY);
  for(int i=0;i<100;i=i+1) {
    int pressed=gpio_get_level(5)==0;
    if(pressed!=last_pressed) {
      local_events=local_events+1;
      last_pressed=pressed;
    }
    gpio_set_level(4,pressed);
    if(wifiStatus()!=3 && i%10==0) {
      // TODO
    }
    vTaskDelay(10);
  }
}
