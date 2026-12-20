// B86-PARTS: lamp,button,pot,sensor,display
// TODO: Lascia che il pulsante comandi il LED anche quando mancano il sensore o la rete. Segnala una misura assente e una scrittura fallita. Quando i servizi tornano, mostra e salva di nuovo la lettura 25. Il task di rapporto aggiorna anche le barre del sensore e della manopola sull’OLED; un display assente non deve bloccare il comando locale.
// B86-CIRCUIT: instrument
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int eventi_locali=0;
int ultimo_premuto=0;
int disegna_barra(int pagina,int larghezza) {
  unsigned char comando[4];
  comando[0]=0;comando[1]=0xB0+pagina;
  comando[2]=0;comando[3]=0x12;
  if(i2cWriteBytes(0x3C,comando,4)!=0) return 0;
  unsigned char pixel[65];
  pixel[0]=0x40;
  for(int colonna=0;colonna<64;colonna=colonna+1) {
    pixel[colonna+1]=colonna<larghezza ? 0x7E : 0;
  }
  return i2cWriteBytes(0x3C,pixel,65)==0;
}
QueueHandle_t letture;
int soglia=0;
int ultima_lettura=-1;
void misura(void *argomento) {
  for(int i=0;i<20;i=i+1) {
    int valore=0;
    i2cReadRegister(0x48,0,&valore);
    if(valore<0 || valore>99) valore=-1;
    xQueueSend(letture,&valore,0);
    vTaskDelay(50);
  }
  vTaskDelete(NULL);
}
void riferisci(void *argomento) {
  for(int i=0;i<100;i=i+1) {
    int valore=-1;
    if(xQueueReceive(letture,&valore,0)) {
      ultima_lettura=valore;
      int manopola=adc_read(1);
      soglia=manopola*100/4095;
      if(!disegna_barra(2,valore<0 ? 0 : valore*64/100)
         || !disegna_barra(4,manopola*64/4095)) {
        puts("Display non disponibile");
      }
      if(valore<0) {
        puts("Non disponibile");
      } else {
        printf("%d\n",valore);
        if(!preferencesPut("last",valore)) {
          puts("Scrittura fallita");
        }
        if(mqttStatus()) {
          char contenuto[3];
          contenuto[0]='0'+valore/10;
          contenuto[1]='0'+valore%10;
          contenuto[2]=0;
          mqttPublish("club/reading",contenuto);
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
  letture=xQueueCreate(4,sizeof(int));
  xTaskCreatePinnedToCore(misura,"misura",4096,
                          NULL,2,NULL,0);
  xTaskCreatePinnedToCore(riferisci,"rapporto",4096,
                          NULL,1,NULL,1);
  for(int i=0;i<100;i=i+1) {
    int premuto=gpio_get_level(5)==0;
    if(premuto!=ultimo_premuto) {
      eventi_locali=eventi_locali+1;
      ultimo_premuto=premuto;
    }
    gpio_set_level(4,premuto);
    if(i==0) {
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
