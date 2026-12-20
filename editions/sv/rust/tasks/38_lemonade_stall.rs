// UPPGIFT: Lemonadkiosken
// POÄNG: 25
// BOK: 30
// MÅL: Gör klart salj() och fyll_pa(), som lånar kiosken med &mut. En
// försäljning kräver att det finns muggar nog; en påfyllning kräver
// pengar nog. Kör eftermiddagen i main och skriv ut muggarna som är
// kvar, sålda muggar och kassan.
// FÖRVÄNTAT:
// Sålde 4 muggar
// Sålde 3 muggar
// Bara 3 kvar, kan inte sälja 5
// För lite pengar i kassan
// Fyllde på 12 muggar för 300 c
// Sålde 5 muggar
// Sålde 6 muggar
// Muggar kvar: 4
// Sålda muggar: 18
// Kassa: 600 c
// SLUT
struct Kiosk {
    muggar: u32,
    kontanter: u32,
    salda: u32,
}

fn salj(kiosk: &mut Kiosk, onskat: u32, pris: u32) {
    // TODO: sälj bara när det finns muggar nog, och säg till.
    kiosk.muggar -= onskat;
    kiosk.kontanter += onskat * pris;
    println!("Sålde {onskat} muggar");
}

// TODO: fyll_pa(kiosk, muggar, kostnad)

fn main() {
    let mut kiosk = Kiosk { muggar: 10, kontanter: 0, salda: 0 };
    salj(&mut kiosk, 4, 50);
    salj(&mut kiosk, 3, 50);
    // TODO: sälj 5, fyll på 12 för 400 c, fyll på 12 för 300 c, sälj 5, sälj 6.
    println!("Muggar kvar: {}", kiosk.muggar);
    println!("Sålda muggar: {}", kiosk.salda);
    println!("Kassa: {} c", kiosk.kontanter);
}
