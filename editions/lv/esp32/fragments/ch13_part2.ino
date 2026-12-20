// B86-CIRCUIT: instrument
if (neapstradats < 1700) lampa_ieslegta = true;
if (neapstradats > 1900) lampa_ieslegta = false;
digitalWrite(4, lampa_ieslegta);
