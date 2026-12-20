// AUFGABE: Der Wechselgeldautomat
// PUNKTE: 20
// BUCH: 35
// ZIEL: Zahl 87 Cent mit so wenigen Münzen wie möglich aus (50, 20, 10, 5, 2,
// 1). Gib nur die Münzen aus, die gebraucht werden, und dann, was übrig
// ist.
// ERWARTET:
// 1 x 50 Cent
// 1 x 20 Cent
// 1 x 10 Cent
// 1 x 5 Cent
// 1 x 2 Cent
// Rest: 0
// ENDE
fn auszahlen(betrag: u32, muenze: u32) -> u32 {
    let anzahl = betrag / muenze;
    println!("{anzahl} x {muenze} Cent");
    betrag % muenze
}

fn main() {
    let mut uebrig = 87;
    uebrig = auszahlen(uebrig, 50);
    println!("Rest: {uebrig}");
}
