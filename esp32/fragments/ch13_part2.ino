// B86-CIRCUIT: instrument
if (raw < 1700) lamp_on = true;
if (raw > 1900) lamp_on = false;
digitalWrite(4, lamp_on);
