// AUFGABE: Das Keksbudget
// PUNKTE: 10
// BUCH: 17
// ZIEL: Option hat 10 Kekse und frisst 3 am Tag. Gib nach jedem Tag aus, was
// übrig ist, solange es für einen ganzen Tag reicht, dann die Zeile fürs
// Wochenende.
// ERWARTET:
// Tag 1: noch 7 übrig
// Tag 2: noch 4 übrig
// Tag 3: noch 1 übrig
// Options Kekse fürs Wochenende: 1
// ENDE
fn main() {
    let mut kekse = 10;
    let pro_tag = 3;
    // TODO: wiederholen, solange die Kekse für einen Tag reichen.
    kekse -= pro_tag;
    println!("Tag 1: noch {kekse} übrig");
}
