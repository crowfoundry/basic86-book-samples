// AUFGABE: Der Wortdetektiv
// PUNKTE: 20
// BUCH: 25
// ZIEL: Untersuch den Satz Zeichen für Zeichen: Zähl die Buchstaben (keine
// Leerzeichen), die Vokale (a e i o u und das große O) und die Wörter,
// und bau einen String aus dem ersten Buchstaben jedes Worts.
// ERWARTET:
// Text: Option jagt den Postboten am Dienstag
// Buchstaben: 32
// Vokale: 12
// Wörter: 6
// Initialen: OjdPaD
// ENDE
fn main() {
    let text = String::from("Option jagt den Postboten am Dienstag");
    let mut buchstaben = 0;
    for c in text.chars() {
        if c != ' ' {
            buchstaben += 1;
        }
    }
    println!("Text: {text}");
    println!("Buchstaben: {buchstaben}");
    // TODO: Vokale, Wörter und der String mit den Initialen.
}
