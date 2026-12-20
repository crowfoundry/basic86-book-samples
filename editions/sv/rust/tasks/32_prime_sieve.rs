// UPPGIFT: Primtalssållet
// POÄNG: 30
// BOK: 24
// MÅL: Börja med 101 värden som är true. För varje n från 2, så länge n * n
// <= 100, som fortfarande är true: stryk (gör false) n*n, n*n+n, n*n+2n
// ... Skriv ut talen som fortfarande är true och sedan hur många de är.
// FÖRVÄNTAT:
// 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97
// 25 primtal upp till 100
// SLUT
fn main() {
    let mut ar_primtal = [true; 101];
    ar_primtal[0] = false;
    ar_primtal[1] = false;
    // Stryker bara 2:ans multiplar. TODO: gör det för varje n.
    let mut m = 4;
    while m <= 100 {
        ar_primtal[m] = false;
        m += 2;
    }
    for i in 0..ar_primtal.len() {
        if ar_primtal[i] {
            print!("{i} ");
        }
    }
    println!();
}
