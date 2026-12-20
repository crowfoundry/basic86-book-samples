// B86-CIRCUIT: instrument
if (bruto < 1700) encendida = true;
if (bruto > 1900) encendida = false;
digitalWrite(4, encendida);
