struct Konto {
    besitzer: String,
    kontostand: i32,
    verlauf: Vec<i32>,
}

fn buchen(konto: Konto, aenderung: i32) -> Konto {
    let mut karte = konto;
    karte.kontostand += aenderung;
    karte.verlauf.push(aenderung);
    karte
}

fn main() {
    let mut konto = Konto {
        besitzer: String::from("Oskar"),
        kontostand: 500,
        verlauf: Vec::new(),
    };
    konto = buchen(konto, 200);
    konto = buchen(konto, -150);
    konto = buchen(konto, -80);
    konto = buchen(konto, 200);
    konto = buchen(konto, -320);

    println!("Konto von {}, Start mit 500 c",
        konto.besitzer);
    let mut ausgegeben = 0;
    let mut groesster = 0;
    for i in 0..konto.verlauf.len() {
        let aenderung = konto.verlauf[i];
        if aenderung >= 0 {
            println!("{}. rein {} c",
                i + 1, aenderung);
        } else {
            println!("{}. raus {} c",
                i + 1, -aenderung);
            ausgegeben -= aenderung;
            if -aenderung > groesster {
                groesster = -aenderung;
            }
        }
    }
    println!(
        "Ausgegeben: {} c, größter Betrag: {} c",
        ausgegeben, groesster
    );
    println!("Kontostand: {} c", konto.kontostand);
}
