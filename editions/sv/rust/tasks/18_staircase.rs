// UPPGIFT: Den trasiga trappan
// POÄNG: 20
// BOK: 18
// MÅL: Gå uppför 20 trappsteg, tre i taget, med loop. Steg 9 är trasigt:
// hoppa över det med continue. Sluta med break när du når toppen, och
// räkna hoppen.
// FÖRVÄNTAT:
// Hopp 1: steg 3
// Hopp 2: steg 6
// Steg 9 är trasigt, hoppa igen
// Hopp 3: steg 12
// Hopp 4: steg 15
// Hopp 5: steg 18
// Toppen nådd på steg 21
// 6 hopp
// SLUT
fn main() {
    let hogsta = 20;
    let mut steg = 0;
    loop {
        steg += 3;
        // TODO: hoppa över steg 9, räkna hoppen, sluta vid toppen.
        if steg >= hogsta {
            break;
        }
    }
    println!("{steg}");
}
