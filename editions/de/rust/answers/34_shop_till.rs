use std::io;

fn main() {
    let mut zeile = String::new();
    io::stdin().read_line(&mut zeile).unwrap();
    let anzahl: u32 = zeile.trim().parse().unwrap();
    let mut gesamt = 0;
    let mut teuerster = 0;
    for artikel in 1..=anzahl {
        let mut preiszeile = String::new();
        io::stdin()
            .read_line(&mut preiszeile)
            .unwrap();
        let preis: u32 =
            preiszeile.trim().parse().unwrap();
        println!("Artikel {artikel}: {preis} c");
        gesamt += preis;
        if preis > teuerster {
            teuerster = preis;
        }
    }
    println!("Gesamt: {gesamt} c");
    println!("Am teuersten: {teuerster} c");
    println!("Durchschnitt: {} c", gesamt / anzahl);
}
