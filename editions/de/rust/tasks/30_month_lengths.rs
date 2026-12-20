// AUFGABE: Wie lang ist ein Monat?
// PUNKTE: 15
// BUCH: 23
// ZIEL: Gib aus, wie viele Tage jeder Monat hat (kein Schaltjahr), mit einem
// einzigen match und | für die Monate, die gleich lang sind, und dann
// die Summe für das ganze Jahr.
// ERWARTET:
// Monat 1: 31 Tage
// Monat 2: 28 Tage
// Monat 3: 31 Tage
// Monat 4: 30 Tage
// Monat 5: 31 Tage
// Monat 6: 30 Tage
// Monat 7: 31 Tage
// Monat 8: 31 Tage
// Monat 9: 30 Tage
// Monat 10: 31 Tage
// Monat 11: 30 Tage
// Monat 12: 31 Tage
// Ein Jahr: 365 Tage
// ENDE
fn main() {
    for monat in 1..=12 {
        let tage = 31; // TODO: Ein match entscheidet die Tage.
        println!("Monat {monat}: {tage} Tage");
    }
    // TODO: das ganze Jahr zusammenzählen.
}
