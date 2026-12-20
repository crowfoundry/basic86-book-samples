fn auszahlen(betrag: u32, muenze: u32) -> u32 {
    let anzahl = betrag / muenze;
    if anzahl > 0 {
        println!("{anzahl} x {muenze} Cent");
    }
    betrag % muenze
}

fn main() {
    let mut uebrig = 87;
    uebrig = auszahlen(uebrig, 50);
    uebrig = auszahlen(uebrig, 20);
    uebrig = auszahlen(uebrig, 10);
    uebrig = auszahlen(uebrig, 5);
    uebrig = auszahlen(uebrig, 2);
    uebrig = auszahlen(uebrig, 1);
    println!("Rest: {uebrig}");
}
