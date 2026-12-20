// UPPGIFT: Orddetektiven
// POÄNG: 20
// BOK: 25
// MÅL: Undersök meningen ett tecken (char) i taget: räkna bokstäverna (inte
// mellanslagen), vokalerna (a e i o u y å ä ö, och stora O) och orden,
// och bygg en String av varje ords första bokstav.
// FÖRVÄNTAT:
// Text: Option jagar brevbäraren på tisdagar
// Bokstäver: 32
// Vokaler: 13
// Ord: 5
// Initialer: Ojbpt
// SLUT
fn main() {
    let text = String::from("Option jagar brevbäraren på tisdagar");
    let mut bokstaver = 0;
    for c in text.chars() {
        if c != ' ' {
            bokstaver += 1;
        }
    }
    println!("Text: {text}");
    println!("Bokstäver: {bokstaver}");
    // TODO: vokaler, ord och String-en med initialer.
}
