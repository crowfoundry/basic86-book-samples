// B86-PARTS: lamp,button,pot,sensor,display
// TODO: Encuentra lo que falta en la copia del proyecto y repite la misma prueba con el mismo resultado. La tarea de informe actualiza también las barras del sensor y del mando en la OLED; la ausencia de pantalla no debe bloquear el control local.
// B86-CIRCUIT: instrument
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int eventos_locales=0;
int ultimo_pulsado=0;
int dibujar_barra(int pagina,int ancho) {
  unsigned char orden[4];
  orden[0]=0;orden[1]=0xB0+pagina;
  orden[2]=0;orden[3]=0x12;
  if(i2cWriteBytes(0x3D,orden,4)!=0) return 0;
  unsigned char pixeles[65];
  pixeles[0]=0x40;
  for(int columna=0;columna<64;columna=columna+1) {
    pixeles[columna+1]=columna<ancho ? 0x7E : 0;
  }
  return i2cWriteBytes(0x3C,pixeles,65)==0;
}
QueueHandle_t lecturas;
int umbral=0;
int ultima_lectura=-1;
void muestrear(void *argumento) {
  for(int i=0;i<20;i=i+1) {
    int valor=0;
    if(i2cReadRegister(0x48,0,&valor)!=0
       || valor<0 || valor>99) valor=-1;
    xQueueSend(lecturas,&valor,0);
    vTaskDelay(50);
  }
  vTaskDelete(NULL);
}
void informar(void *argumento) {
  for(int i=0;i<100;i=i+1) {
    int valor=-1;
    if(xQueueReceive(lecturas,&valor,0)) {
      ultima_lectura=valor;
      int mando=adc_read(1);
      umbral=mando*100/4095;
      if(!dibujar_barra(2,valor<0 ? 0 : valor*64/100)
         || !dibujar_barra(4,mando*64/4095)) {
        puts("Pantalla no disponible");
      }
      if(valor<0) {
        puts("No disponible");
      } else {
        printf("%d\n",valor);
        if(!preferencesPut("lost",valor)) {
          puts("Error de almacenamiento");
        }
        if(mqttStatus()) {
          char contenido[3];
          contenido[0]='0'+valor/10;
          contenido[1]='0'+valor%10;
          contenido[2]=0;
          mqttPublish("club/reading",contenido);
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
  lecturas=xQueueCreate(4,sizeof(int));
  xTaskCreatePinnedToCore(muestrear,"muestreo",4096,
                          NULL,2,NULL,0);
  xTaskCreatePinnedToCore(informar,"informe",4096,
                          NULL,1,NULL,1);
  for(int i=0;i<100;i=i+1) {
    int pulsado=gpio_get_level(5)==0;
    if(pulsado!=ultimo_pulsado) {
      eventos_locales=eventos_locales+1;
      ultimo_pulsado=pulsado;
    }
    gpio_set_level(4,pulsado);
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
