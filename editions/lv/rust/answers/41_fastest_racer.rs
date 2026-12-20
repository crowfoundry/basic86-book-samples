struct Sacensibnieks {
    vards: String,
    rezultati: Vec<u32>,
}

fn kopa(sacensibnieks: &Sacensibnieks) -> u32 {
    let mut summa = 0;
    for s in &sacensibnieks.rezultati {
        summa += *s;
    }
    summa
}

fn atrakais<'a>(
    a: &'a Sacensibnieks,
    b: &'a Sacensibnieks,
) -> &'a Sacensibnieks {
    if kopa(a) >= kopa(b) { a } else { b }
}

fn main() {
    let lina = Sacensibnieks {
        vards: String::from("Līna"),
        rezultati: vec![41, 47, 52],
    };
    let guss = Sacensibnieks {
        vards: String::from("Guss"),
        rezultati: vec![50, 44, 49],
    };
    let pija = Sacensibnieks {
        vards: String::from("Pija"),
        rezultati: vec![38, 55, 51],
    };
    let benijs = Sacensibnieks {
        vards: String::from("Benijs"),
        rezultati: vec![60, 30, 45],
    };
    let pirmais = atrakais(&lina, &guss);
    let otrais = atrakais(&pija, &benijs);
    println!("1. pusfināls: {} ({})",
        pirmais.vards, kopa(pirmais));
    println!("2. pusfināls: {} ({})",
        otrais.vards, kopa(otrais));
    let cempions = atrakais(pirmais, otrais);
    println!("Finālu uzvar: {} ar {} vārdiem",
        cempions.vards, kopa(cempions));
}
