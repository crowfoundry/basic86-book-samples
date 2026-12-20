// B86-PARTS: lamp,sensor
// TODO: Read the I2C sensor repeatedly. Report Valid for a successful in-range reading and Unavailable while the device is missing. When it returns, use its new reading again.
// B86-CIRCUIT: i2c
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int valid=0;
int unavailable=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  for(int i=0;i<100;i=i+1) {
    int reading=0;
    int status=i2cReadRegister(0x48,0,&reading);
    if(status!=0 && reading>=0 && reading<=100) {
      gpio_set_level(4,reading<30);
      puts("Valid");
      valid=valid+1;
    } else {
      gpio_set_level(4,0);
      puts("Unavailable");
      unavailable=unavailable+1;
    }
    vTaskDelay(10);
  }
}
