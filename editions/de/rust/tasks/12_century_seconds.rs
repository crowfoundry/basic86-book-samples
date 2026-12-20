// AUFGABE: Ein Jahrhundert in Sekunden
// PUNKTE: 15
// BUCH: 13
// ZIEL: Zähl die Sekunden in einem Jahr und in hundert Jahren. Das Jahrhundert
// passt nicht in einen i32: Such dir einen Typ aus, der es fasst.
// ERWARTET:
// Ein Jahr: 31536000 Sekunden
// Ein Jahrhundert: 3153600000 Sekunden
// ENDE
fn main() {
    let sekunden_pro_jahr: i32 = 365 * 24 * 60 * 60;
    println!("Ein Jahr: {sekunden_pro_jahr} Sekunden");
    // TODO: Ein Jahrhundert braucht für beide Kisten einen größeren Typ.
}
