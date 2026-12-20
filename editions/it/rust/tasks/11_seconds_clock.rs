// MISSIONE: L'orologio dei secondi
// PUNTI: 20
// LIBRO: 12
// OBIETTIVO: Trasforma 100000 secondi in giorni, ore, minuti e secondi usando solo
// / e %.
// ATTESO:
// 100000 secondi sono:
// giorni 1, ore 3, minuti 46, secondi 40
// FINE
fn main() {
    let totale = 100000;
    let giorni = totale / 86400;
    // TODO: le ore, i minuti e i secondi che avanzano.
    println!("{totale} secondi sono:");
    println!("giorni {giorni}");
}
