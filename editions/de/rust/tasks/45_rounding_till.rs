// AUFGABE: Die Rundungskasse
// PUNKTE: 15
// BUCH: 36
// ZIEL: Die Bäckerei hat keine 1- und 2-Cent-Münzen, deshalb rundet ihre Kasse
// jede Summe auf die nächsten 5 Cent. Mach runden5() fertig und zähl
// zusammen, was für alle vier Körbe bezahlt wurde.
// ERWARTET:
// 118 c -> zahle 120 c
// 241 c -> zahle 240 c
// 99 c -> zahle 100 c
// 300 c -> zahle 300 c
// Heute bezahlt: 760 c
// ENDE
fn runden5(cent: u32) -> u32 {
    // TODO: auf die nächsten 5 Cent runden (2 wird abgerundet, 3 aufgerundet).
    cent
}

fn main() {
    let koerbe: [u32; 4] = [118, 241, 99, 300];
    for gesamt in koerbe {
        let bezahlen = runden5(gesamt);
        println!("{gesamt} c -> zahle {bezahlen} c");
    }
    // TODO: Zähl zusammen, was bezahlt wurde, und gib die letzte Zeile aus.
}
