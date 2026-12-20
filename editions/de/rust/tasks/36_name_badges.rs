// AUFGABE: Namensschilder
// PUNKTE: 20
// BUCH: 28
// ZIEL: abzeichen() nimmt einen Namen und gibt ein Namensschild zurück. Mach
// Schilder für Laura und Oskar, gib danach trotzdem noch Lauras Namen
// aus und gib dann Oskars Schild an einen neuen Besitzer namens verwahrt
// weiter.
// ERWARTET:
// *** Laura ***
// *** Oskar ***
// Lauras Name ist noch da: Laura
// Verwahrt vom Club: *** Oskar ***
// ENDE
fn abzeichen(name: String) -> String {
    let mut karte = String::from("*** ");
    karte.push_str(&name);
    karte.push_str(" ***");
    karte
}

fn main() {
    let erster = String::from("Laura");
    let karte1 = abzeichen(erster);
    println!("{karte1}");
    // TODO: Gib hier auch Lauras Namen aus (abzeichen() hat ihn genommen: gib ihm einen clone),
    // dann Oskars Schild und seinen neuen Besitzer.
}
