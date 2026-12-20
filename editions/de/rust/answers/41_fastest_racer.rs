struct Teilnehmer {
    name: String,
    wertungen: Vec<u32>,
}

fn gesamt(teilnehmer: &Teilnehmer) -> u32 {
    let mut summe = 0;
    for s in &teilnehmer.wertungen {
        summe += *s;
    }
    summe
}

fn schneller<'a>(
    a: &'a Teilnehmer,
    b: &'a Teilnehmer,
) -> &'a Teilnehmer {
    if gesamt(a) >= gesamt(b) { a } else { b }
}

fn main() {
    let lina = Teilnehmer {
        name: String::from("Lina"),
        wertungen: vec![41, 47, 52],
    };
    let gus = Teilnehmer {
        name: String::from("Gus"),
        wertungen: vec![50, 44, 49],
    };
    let pia = Teilnehmer {
        name: String::from("Pia"),
        wertungen: vec![38, 55, 51],
    };
    let benny = Teilnehmer {
        name: String::from("Benny"),
        wertungen: vec![60, 30, 45],
    };
    let erster = schneller(&lina, &gus);
    let zweiter = schneller(&pia, &benny);
    println!("Halbfinale 1: {} ({})",
        erster.name, gesamt(erster));
    println!("Halbfinale 2: {} ({})",
        zweiter.name, gesamt(zweiter));
    let meister = schneller(erster, zweiter);
    println!("Sieger: {} mit {} Wörtern",
        meister.name, gesamt(meister));
}
