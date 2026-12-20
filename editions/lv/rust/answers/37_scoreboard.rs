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

fn skaitit_virs(
    rezultati: &Vec<u32>,
    robeza: u32,
) -> u32 {
    let mut skaits = 0;
    for s in rezultati {
        if *s > robeza {
            skaits += 1;
        }
    }
    skaits
}

fn main() {
    let rezultati: Vec<u32> =
        vec![55, 61, 48, 72, 66, 59, 70];
    println!("Kopā: {}", kopa(&rezultati));
    println!("Labākais: {}", labakais(&rezultati));
    println!(
        "Virs 60: {}",
        skaitit_virs(&rezultati, 60),
    );
    println!(
        "Virs 65: {}",
        skaitit_virs(&rezultati, 65),
    );
    println!(
        "Rezultāti saglabāti: {}",
        rezultati.len(),
    );
}
