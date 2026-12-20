let x = 5;           // a box that does not change
let mut y = 0;       // a box that may change
let z: i64 = 10;     // with its type written out
y = y + 1;           // put a new value in
y += 1;              // the same, shorter
                     // (also -= *= /= %=)
let x = x * 2;       // shadowing: a new box
                     // with the same name
// a comment          /* also a comment */
