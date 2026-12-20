let x = 5;           // una scatola che non cambia
let mut y = 0;       // una scatola che può cambiare
let z: i64 = 10;     // con il tipo scritto
y = y + 1;           // ci mette un valore nuovo
y += 1;              // lo stesso, più corto
                     // (anche -= *= /= %=)
let x = x * 2;       // shadowing: una scatola nuova
                     // con lo stesso nome
// un commento        /* anche questo */
