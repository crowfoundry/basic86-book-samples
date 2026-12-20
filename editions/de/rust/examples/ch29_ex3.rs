fn gesamt(wertungen: &Vec<u32>) -> u32 {
    let mut summe = 0;
    for s in wertungen {
        summe += *s;
    }
    summe
}

fn bester(wertungen: &Vec<u32>) -> u32 {
    let mut hoechster = 0;
    for s in wertungen {
        if *s > hoechster {
            hoechster = *s;
        }
    }
    hoechster
}

fn main() {
    let wertungen: Vec<u32> = vec![41, 47, 52, 38];
    println!("Zusammen: {}", gesamt(&wertungen));
    println!("Rekord: {}", bester(&wertungen));
    println!("Rennen: {}", wertungen.len());
}
