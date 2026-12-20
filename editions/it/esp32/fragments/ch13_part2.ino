// B86-CIRCUIT: instrument
if (grezzo < 1700) lampada_accesa = true;
if (grezzo > 1900) lampada_accesa = false;
digitalWrite(4, lampada_accesa);
