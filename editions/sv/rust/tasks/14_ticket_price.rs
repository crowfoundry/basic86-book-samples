// UPPGIFT: Biljettpriser
// POÄNG: 15
// BOK: 15
// MÅL: Under 4 år går gratis, under 16 betalar 250 c, 65 och äldre betalar
// 300 c, alla andra 500 c. Använd if som ett värde för åldrarna 9 och
// 70.
// FÖRVÄNTAT:
// Ålder 9: 250 c
// Ålder 70: 300 c
// SLUT
fn main() {
    let alder = 9;
    let pris = if alder < 16 { 250 } else { 500 };
    println!("Ålder {alder}: {pris} c");
    // TODO: alla fyra priserna, sedan ålder 70 också.
}
