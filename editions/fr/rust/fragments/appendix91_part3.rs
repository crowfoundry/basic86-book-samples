if a > b { ... } else if a == b { ... } else { ... }
let plus_grand = if a > b { a } else { b };
while condition { ... }
loop { ... break; }
for i in 1..=10 { ... }      // de 1 à 10 ; 1..10 : 1 à 9
continue;                    // passer au tour suivant
match n { 1 => ..., 2 | 3 => ..., 4..=9 => ...,
          _ => ... }
