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

fn main() {
    let poanglista: Vec<u32> = vec![41, 47, 52, 38];
    println!("Totalt: {}", totalt(&poanglista));
    println!("Bäst: {}", basta(&poanglista));
    println!("Antal lopp: {}", poanglista.len());
}
