// MISSIONE: Trova i numeri primi
// PUNTI: 20
// LIBRO: 22
// OBIETTIVO: Stampa su una riga tutti i numeri primi da 1 a 50. Un numero primo si
// divide solo per 1 e per se stesso.
// ATTESO:
// 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
// FINE
fn e_primo(n: u32) -> bool {
    // TODO: prova i divisori da 2 finché d * d <= n.
    n > 1
}

fn main() {
    for n in 1..=10 {
        if e_primo(n) {
            print!("{n} ");
        }
    }
    println!();
}
