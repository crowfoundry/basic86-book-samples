use std::io;

fn teuerster(preise: &Vec<u32>) -> Option<u32> {
    if preise.is_empty() {
        return None;
    }
    let mut hoechster = preise[0];
    for p in preise {
        if *p > hoechster {
            hoechster = *p;
        }
    }
    Some(hoechster)
}

fn main() {
    let mut preise: Vec<u32> = Vec::new();
    for n in 1..=6 {
        let mut zeile = String::new();
        io::stdin().read_line(&mut zeile).unwrap();
        match zeile.trim().parse::<u32>() {
            Ok(p) => preise.push(p),
            Err(e) => {
                let ungueltig = zeile.trim();
                print!("Zeile {n}: \"{ungueltig}\" ");
                println!("ist kein Preis ({e})");
            }
        }
    }
    let mut gesamt = 0;
    for p in &preise {
        gesamt += *p;
    }
    let anzahl = preise.len();
    println!("{anzahl} Preise, gesamt {gesamt} c");
    match teuerster(&preise) {
        Some(p) => println!("Am teuersten: {p} c"),
        None => println!("Gar keine Preise"),
    }
}
