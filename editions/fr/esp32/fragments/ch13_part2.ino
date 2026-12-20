// B86-CIRCUIT: instrument
if (brut < 1700) lampe_allumee = true;
if (brut > 1900) lampe_allumee = false;
digitalWrite(4, lampe_allumee);
