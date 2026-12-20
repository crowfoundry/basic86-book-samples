// B86-PARTS:
// TODO: Guarda el ajuste antes del sueño y recupéralo después del despertar por temporizador.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int visitas=0;

void app_main(void) {
  visitas=visitas+1;
  int arranques=preferencesGet("boots",0)+1;
  preferencesPut("boots",arranques);
  int causa=esp_sleep_get_wakeup_cause();
  if(causa==ESP_SLEEP_WAKEUP_TIMER) {
    puts("Despertar por temporizador");
    printf("%d\n",preferencesGet("level",40));
    return;
  }
  preferencesPut("level",0);
  esp_sleep_enable_timer_wakeup(300000);
  esp_deep_sleep_start();
}
