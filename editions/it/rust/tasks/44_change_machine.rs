// MISSIONE: La macchinetta del resto
// PUNTI: 20
// LIBRO: 35
// OBIETTIVO: Dai 87 centesimi con meno monete possibile (50, 20, 10, 5, 2, 1).
// Stampa solo le monete usate, poi quello che avanza.
// ATTESO:
// 1 x 50 centesimi
// 1 x 20 centesimi
// 1 x 10 centesimi
// 1 x 5 centesimi
// 1 x 2 centesimi
// avanzano: 0
// FINE
fn eroga(importo: u32, moneta: u32) -> u32 {
    let conta = importo / moneta;
    println!("{conta} x {moneta} centesimi");
    importo % moneta
}

fn main() {
    let mut rimasti = 87;
    rimasti = eroga(rimasti, 50);
    println!("avanzano: {rimasti}");
}
