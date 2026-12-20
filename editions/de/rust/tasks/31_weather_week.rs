// AUFGABE: Eine Woche Wetter
// PUNKTE: 25
// BUCH: 24
// ZIEL: Finde den kältesten und den wärmsten Tag (als Tagesnummer, ab 1), den
// Durchschnitt in ganzen Grad und gib alle Tage, die wärmer als der
// Durchschnitt waren, auf einer Zeile aus.
// ERWARTET:
// Am kältesten: Tag 2 mit -1 Grad
// Am wärmsten: Tag 6 mit 11 Grad
// Durchschnitt: 4 Grad
// Wärmer als der Durchschnitt: Tag 3 Tag 4 Tag 5 Tag 6
// ENDE
fn main() {
    let temperaturen = [3, -1, 5, 8, 6, 11, 2];
    let mut summe = 0;
    for i in 0..temperaturen.len() {
        summe += temperaturen[i];
    }
    println!("Summe: {summe}");
    // TODO: kältester, wärmster, Durchschnitt und die wärmeren Tage.
}
