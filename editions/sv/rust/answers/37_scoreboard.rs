fn totalt(poanglista: &Vec<u32>) -> u32 {
    let mut summa = 0;
    for s in poanglista {
        summa += *s;
    }
    summa
}

fn basta(poanglista: &Vec<u32>) -> u32 {
    let mut hogsta = 0;
    for s in poanglista {
        if *s > hogsta {
            hogsta = *s;
        }
    }
    hogsta
}

fn rakna_over(
    poanglista: &Vec<u32>,
    grans: u32,
) -> u32 {
    let mut antal = 0;
    for s in poanglista {
        if *s > grans {
            antal += 1;
        }
    }
    antal
}

fn main() {
    let poanglista: Vec<u32> =
        vec![55, 61, 48, 72, 66, 59, 70];
    let over60 = rakna_over(&poanglista, 60);
    let over65 = rakna_over(&poanglista, 65);
    println!("Totalt: {}", totalt(&poanglista));
    println!("Bäst: {}", basta(&poanglista));
    println!("Över 60: {over60}");
    println!("Över 65: {over65}");
    println!("Sparade resultat: {}", poanglista.len());
}
