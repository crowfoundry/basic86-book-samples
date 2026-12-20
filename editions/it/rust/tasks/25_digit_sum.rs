// MISSIONE: Somma delle cifre
// PUNTI: 15
// LIBRO: 22
// OBIETTIVO: Somma le cifre di 1986, 2026 e 99999. Indizio: n % 10 è l'ultima cifra
// e n / 10 la toglie.
// ATTESO:
// 1986: 24
// 2026: 10
// 99999: 45
// FINE
fn somma_cifre(inizio: u32) -> u32 {
    let n = inizio;
    // TODO: cicla finché n > 0, aggiungendo ogni volta l'ultima cifra.
    n % 10
}

fn main() {
    println!("1986: {}", somma_cifre(1986));
}
