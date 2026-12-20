if a > b { ... } else if a == b { ... } else { ... }
let bigger = if a > b { a } else { b };
while condition { ... }
loop { ... break; }
for i in 1..=10 { ... }      // 1 to 10;  1..10 is 1 to 9
continue;                    // skip to the next round
match n { 1 => ..., 2 | 3 => ..., 4..=9 => ...,
          _ => ... }
