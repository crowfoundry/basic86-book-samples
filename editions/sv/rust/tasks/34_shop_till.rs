// UPPGIFT: Butikskassan
// POÄNG: 25
// BOK: 26
// MÅL: Första raden med indata säger hur många priser som följer. Läs in
// varje pris, skriv ut varje vara, och sedan summan, den dyraste varan
// och medelpriset (i hela cent). TESTA har med sig sina egna fem priser.
// INDATA:
// 5
// 120
// 85
// 240
// 60
// 99
// SLUT
// FÖRVÄNTAT:
// Vara 1: 120 c
// Vara 2: 85 c
// Vara 3: 240 c
// Vara 4: 60 c
// Vara 5: 99 c
// Totalt: 604 c
// Dyrast: 240 c
// Medelpris: 120 c
// SLUT
use std::io;

fn main() {
    let mut textrad = String::new();
    io::stdin().read_line(&mut textrad).unwrap();
    let antal: u32 = textrad.trim().parse().unwrap();
    println!("{antal} varor");
    // TODO: läs in antal priser, ett per rad, och lägg ihop dem.
}
