// AUFGABE: Das Taschengeldkonto
// PUNKTE: 25
// BUCH: 27
// ZIEL: Buch die fünf Änderungen mit buchen() und gib dann einen Kontoauszug
// aus: jede Änderung als rein oder raus, was insgesamt ausgegeben wurde,
// der größte Betrag und der Kontostand.
// ERWARTET:
// Konto von Oskar, Start mit 500 c
// 1. rein 200 c
// 2. raus 150 c
// 3. raus 80 c
// 4. rein 200 c
// 5. raus 320 c
// Ausgegeben: 550 c, größter Betrag: 320 c
// Kontostand: 350 c
// ENDE
struct Konto {
    besitzer: String,
    kontostand: i32,
    verlauf: Vec<i32>,
}

fn buchen(konto: Konto, aenderung: i32) -> Konto {
    let mut karte = konto;
    karte.kontostand += aenderung;
    // TODO: Merk dir die Änderung im verlauf.
    karte
}

fn main() {
    let mut konto = Konto {
        besitzer: String::from("Oskar"),
        kontostand: 500,
        verlauf: Vec::new(),
    };
    konto = buchen(konto, 200);
    // TODO: dann -150, -80, 200 und -320, und der Kontoauszug.
    println!("Konto von {}, Start mit 500 c", konto.besitzer);
    println!("Kontostand: {} c", konto.kontostand);
}
