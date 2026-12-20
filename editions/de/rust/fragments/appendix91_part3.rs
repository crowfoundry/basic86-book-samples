if a > b { ... } else if a == b { ... } else { ... }
let groesser = if a > b { a } else { b };
while bedingung { ... }
loop { ... break; }
for i in 1..=10 { ... }      // 1 bis 10
                             // (1..10 ist 1 bis 9)
continue;                    // weiter zur nächsten Runde
match n { 1 => ..., 2 | 3 => ..., 4..=9 => ...,
          _ => ... }
