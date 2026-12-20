// MISSIONE: Il crivello dei numeri primi
// PUNTI: 30
// LIBRO: 24
// OBIETTIVO: Parti da 101 valori true. Per ogni n da 2 in su, finché n * n <= 100,
// se è ancora true cancella (rendi false) n*n, n*n+n, n*n+2n ... Stampa
// i numeri rimasti true, poi quanti sono.
// ATTESO:
// 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97
// 25 numeri primi fino a 100
// FINE
fn main() {
    let mut e_primo = [true; 101];
    e_primo[0] = false;
    e_primo[1] = false;
    // Cancella solo i multipli di 2. TODO: fallo per ogni n.
    let mut m = 4;
    while m <= 100 {
        e_primo[m] = false;
        m += 2;
    }
    for i in 0..e_primo.len() {
        if e_primo[i] {
            print!("{i} ");
        }
    }
    println!();
}
