// AUFGABE: Das Sparschwein
// PUNKTE: 10
// BUCH: 9
// ZIEL: Fang mit einem leeren Sparschwein an. Leg jede Woche 150 c hinein,
// nimm in Woche 2 80 c heraus, und am Ende verdoppelt Oma alles. Benutze
// nur += -= und *=.
// ERWARTET:
// Woche 1: 150 c
// Woche 2: 220 c
// Woche 3: 370 c
// Oma hat verdoppelt: 740 c
// ENDE
fn main() {
    let mut sparschwein = 0;
    sparschwein += 150;
    println!("Woche 1: {sparschwein} c");
    // TODO: Woche 2 und 3, dann Oma.
}
