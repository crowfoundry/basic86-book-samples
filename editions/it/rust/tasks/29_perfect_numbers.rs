// MISSIONE: Numeri perfetti, in fretta
// PUNTI: 30
// LIBRO: 22
// OBIETTIVO: Trova tutti i numeri perfetti sotto 10000. Provare ogni divisore
// esaurisce il carburante: i divisori vanno a coppie, quindi prova solo
// finché d * d <= n.
// ATTESO:
// 6 è perfetto
// 28 è perfetto
// 496 è perfetto
// 8128 è perfetto
// FINE
fn somma_divisori(n: u32) -> u32 {
    let mut somma = 0;
    for d in 1..n {
        if n % d == 0 {
            somma += d;
        }
    }
    somma
}

fn main() {
    // Funziona, ma è troppo lento per lo ZM-801. Rendi più veloce somma_divisori.
    for n in 2..10000 {
        if somma_divisori(n) == n {
            println!("{n} è perfetto");
        }
    }
}
