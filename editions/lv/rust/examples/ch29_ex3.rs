fn kopa(rezultati: &Vec<u32>) -> u32 {
    let mut summa = 0;
    for s in rezultati {
        summa += *s;
    }
    summa
}

fn labakais(rezultati: &Vec<u32>) -> u32 {
    let mut augstakais = 0;
    for s in rezultati {
        if *s > augstakais {
            augstakais = *s;
        }
    }
    augstakais
}

fn main() {
    let rezultati: Vec<u32> = vec![41, 47, 52, 38];
    println!("Kopā: {}", kopa(&rezultati));
    println!("Labākais: {}", labakais(&rezultati));
    println!("Braucienu skaits: {}", rezultati.len());
}
