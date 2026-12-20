// MISSIONE: Il detective dell'overflow
// PUNTI: 15
// LIBRO: 34
// OBIETTIVO: Questo programma va in panico: 15! non entra in un i32. Trova il tipo
// giusto, così vengono stampate tutte e due le righe.
// ATTESO:
// 10! = 3628800
// 15! = 1307674368000
// FINE
fn fattoriale(n: i32) -> i32 {
    let mut risultato = 1;
    for i in 1..=n {
        risultato *= i;
    }
    risultato
}

fn main() {
    println!("10! = {}", fattoriale(10));
    println!("15! = {}", fattoriale(15));
}
