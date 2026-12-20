// AUFGABE: Wahrheitstabelle
// PUNKTE: 10
// BUCH: 14
// ZIEL: Gib die Tabelle von && und || für jedes Paar aus true und false aus,
// so ausgerichtet wie in der erwarteten Ausgabe.
// ERWARTET:
// a     b     und   oder
// true  true  true  true
// true  false false  true
// false true  false  true
// false false false  false
// ENDE
fn main() {
    let t = true;
    let f = false;
    println!("a     b     und   oder");
    println!("{t}  {t}  {}  {}", t && t, t || t);
    // TODO: die anderen drei Zeilen.
    println!("{f}", );
}
