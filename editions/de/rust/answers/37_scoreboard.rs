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

fn zaehle_ueber(
    wertungen: &Vec<u32>,
    grenze: u32,
) -> u32 {
    let mut anzahl = 0;
    for s in wertungen {
        if *s > grenze {
            anzahl += 1;
        }
    }
    anzahl
}

fn main() {
    let wertungen: Vec<u32> =
        vec![55, 61, 48, 72, 66, 59, 70];
    println!("Gesamt: {}", gesamt(&wertungen));
    println!("Bestwert: {}", bester(&wertungen));
    let ueber60 = zaehle_ueber(&wertungen, 60);
    println!("Über 60: {ueber60}");
    let ueber65 = zaehle_ueber(&wertungen, 65);
    println!("Über 65: {ueber65}");
    println!("Gespeichert: {}", wertungen.len());
}
