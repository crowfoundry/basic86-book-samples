// UPPGIFT: Kassan som avrundar
// POÄNG: 15
// BOK: 36
// MÅL: Bageriet har inga 1- och 2-centsmynt, så kassan avrundar varje summa
// till närmaste 5 cent. Gör klart avrunda5() och lägg ihop vad som
// betalades för alla fyra korgarna.
// FÖRVÄNTAT:
// 118 c, betala 120 c
// 241 c, betala 240 c
// 99 c, betala 100 c
// 300 c, betala 300 c
// Betalt i dag: 760 c
// SLUT
fn avrunda5(cent: u32) -> u32 {
    // TODO: avrunda till närmaste 5 cent (2 avrundas nedåt, 3 uppåt).
    cent
}

fn main() {
    let korgar: [u32; 4] = [118, 241, 99, 300];
    for totalt in korgar {
        let att_betala = avrunda5(totalt);
        println!("{totalt} c, betala {att_betala} c");
    }
    // TODO: lägg ihop det som betalades och skriv ut sista raden.
}
