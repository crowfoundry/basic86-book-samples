// UPPGIFT: Ett sekel i sekunder
// POÄNG: 15
// BOK: 13
// MÅL: Räkna sekunderna på ett år med 365 dagar och på hundra sådana år.
// Bortse från skottår. Seklet får inte plats i en i32: välj en typ som
// rymmer det.
// FÖRVÄNTAT:
// Ett år: 31536000 sekunder
// Ett sekel: 3153600000 sekunder
// SLUT
fn main() {
    let sekunder_per_ar: i32 = 365 * 24 * 60 * 60;
    println!("Ett år: {sekunder_per_ar} sekunder");
    // TODO: ett sekel behöver en större typ för båda lådorna.
}
