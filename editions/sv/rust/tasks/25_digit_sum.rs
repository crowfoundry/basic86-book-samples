// UPPGIFT: Siffersumman
// POÄNG: 15
// BOK: 22
// MÅL: Lägg ihop siffrorna i 1986, 2026 och 99999. Tips: n % 10 är sista
// siffran och n / 10 tar bort den.
// FÖRVÄNTAT:
// 1986: 24
// 2026: 10
// 99999: 45
// SLUT
fn siffersumma(borjan: u32) -> u32 {
    let n = borjan;
    // TODO: loopa så länge n > 0 och lägg till sista siffran varje gång.
    n % 10
}

fn main() {
    println!("1986: {}", siffersumma(1986));
}
