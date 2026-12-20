struct Deltagare {
    namn: String,
    poanglista: Vec<u32>,
}

fn totalt(deltagare: &Deltagare) -> u32 {
    let mut summa = 0;
    for s in &deltagare.poanglista {
        summa += *s;
    }
    summa
}

fn snabbare<'a>(
    a: &'a Deltagare,
    b: &'a Deltagare,
) -> &'a Deltagare {
    if totalt(a) >= totalt(b) { a } else { b }
}

fn main() {
    let lina = Deltagare {
        namn: String::from("Lina"),
        poanglista: vec![41, 47, 52],
    };
    let gus = Deltagare {
        namn: String::from("Gus"),
        poanglista: vec![50, 44, 49],
    };
    let pia = Deltagare {
        namn: String::from("Pia"),
        poanglista: vec![38, 55, 51],
    };
    let benny = Deltagare {
        namn: String::from("Benny"),
        poanglista: vec![60, 30, 45],
    };
    let forsta = snabbare(&lina, &gus);
    let andra = snabbare(&pia, &benny);
    println!("Semifinal 1: {} ({})",
        forsta.namn, totalt(forsta));
    println!("Semifinal 2: {} ({})",
        andra.namn, totalt(andra));
    let mastare = snabbare(forsta, andra);
    println!("Mästare: {} med {} ord",
        mastare.namn, totalt(mastare));
}
