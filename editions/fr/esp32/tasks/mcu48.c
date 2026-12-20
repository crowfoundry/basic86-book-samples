// B86-PARTS: lamp,button,pot,sensor,display
// TODO: Retrouve l’élément manquant dans la copie du projet et rejoue le même essai avec le même résultat. La tâche de rapport actualise aussi les barres du capteur et de la molette sur l’OLED ; un écran absent ne doit pas bloquer la commande locale.
// B86-CIRCUIT: instrument
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int evenements_locaux=0;
int dernier_appui=0;
int dessiner_barre(int page,int largeur) {
  unsigned char commande[4];
  commande[0]=0;commande[1]=0xB0+page;
  commande[2]=0;commande[3]=0x12;
  if(i2cWriteBytes(0x3D,commande,4)!=0) return 0;
  unsigned char pixels[65];
  pixels[0]=0x40;
  for(int colonne=0;colonne<64;colonne=colonne+1) {
    pixels[colonne+1]=colonne<largeur ? 0x7E : 0;
  }
  return i2cWriteBytes(0x3C,pixels,65)==0;
}
QueueHandle_t mesures;
int seuil=0;
int derniere_mesure=-1;
void acquerir(void *argument) {
  for(int i=0;i<20;i=i+1) {
    int valeur=0;
    if(i2cReadRegister(0x48,0,&valeur)!=0
       || valeur<0 || valeur>99) valeur=-1;
    xQueueSend(mesures,&valeur,0);
    vTaskDelay(50);
  }
  vTaskDelete(NULL);
}
void rapporter(void *argument) {
  for(int i=0;i<100;i=i+1) {
    int valeur=-1;
    if(xQueueReceive(mesures,&valeur,0)) {
      derniere_mesure=valeur;
      int molette=adc_read(1);
      seuil=molette*100/4095;
      if(!dessiner_barre(2,valeur<0 ? 0 :
        valeur*64/100)
         || !dessiner_barre(4,molette*64/4095)) {
        puts("Écran indisponible");
      }
      if(valeur<0) {
        puts("Indisponible");
      } else {
        printf("%d\n",valeur);
        if(!preferencesPut("lost",valeur)) {
          puts("Échec du stockage");
        }
        if(mqttStatus()) {
          char contenu[3];
          contenu[0]='0'+valeur/10;
          contenu[1]='0'+valeur%10;
          contenu[2]=0;
          mqttPublish("club/reading",contenu);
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
  mesures=xQueueCreate(4,sizeof(int));
  xTaskCreatePinnedToCore(acquerir,"acquisition",4096,
                          NULL,2,NULL,0);
  xTaskCreatePinnedToCore(rapporter,"rapport",4096,
                          NULL,1,NULL,1);
  for(int i=0;i<100;i=i+1) {
    int appuye=gpio_get_level(5)==0;
    if(appuye!=dernier_appui) {
      evenements_locaux=evenements_locaux+1;
      dernier_appui=appuye;
    }
    gpio_set_level(4,appuye);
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
