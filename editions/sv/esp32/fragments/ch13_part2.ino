// B86-CIRCUIT: instrument
if (ravarde < 1700) lampan_tand = true;
if (ravarde > 1900) lampan_tand = false;
digitalWrite(4, lampan_tand);
