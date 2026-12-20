// B86-CIRCUIT: instrument
if (rohwert < 1700) lampe_an = true;
if (rohwert > 1900) lampe_an = false;
digitalWrite(4, lampe_an);
