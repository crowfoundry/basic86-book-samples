fn muenzen_auszahlen(betrag: u32, muenze: u32) -> u32 {
    let anzahl = betrag / muenze;
    if anzahl > 0 {
        println!("  {anzahl} x {muenze} ct");
    }
    betrag % muenze
}

fn main() {
    let preis = 60;
    let bezahlt = 200;
    let mut wechselgeld = bezahlt - preis;
    println!("Wechselgeld: {wechselgeld} ct");
    wechselgeld = muenzen_auszahlen(wechselgeld, 100);
    wechselgeld = muenzen_auszahlen(wechselgeld, 50);
    wechselgeld = muenzen_auszahlen(wechselgeld, 20);
    wechselgeld = muenzen_auszahlen(wechselgeld, 10);
    println!("Übrig: {wechselgeld} ct");
}
