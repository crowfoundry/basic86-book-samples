if a > b { ... } else if a == b { ... } else { ... }
let maggiore = if a > b { a } else { b };
while condizione { ... }
loop { ... break; }
for i in 1..=10 { ... }   // da 1 a 10; 1..10 è da 1 a 9
continue;                 // salta al giro dopo
match n { 1 => ..., 2 | 3 => ..., 4..=9 => ...,
          _ => ... }
