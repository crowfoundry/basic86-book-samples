fn total(scores: &Vec<u32>) -> u32 {
    let mut somme = 0;
    for s in scores {
        somme += *s;
    }
    somme
}

fn meilleur(scores: &Vec<u32>) -> u32 {
    let mut sommet = 0;
    for s in scores {
        if *s > sommet {
            sommet = *s;
        }
    }
    sommet
}

fn compter_au_dessus(
    scores: &Vec<u32>,
    limite: u32,
) -> u32 {
    let mut nombre = 0;
    for s in scores {
        if *s > limite {
            nombre += 1;
        }
    }
    nombre
}

fn main() {
    let scores: Vec<u32> =
        vec![55, 61, 48, 72, 66, 59, 70];
    println!("Total : {}", total(&scores));
    println!("Meilleur : {}", meilleur(&scores));
    println!(
        "Au-dessus de 60 : {}",
        compter_au_dessus(&scores, 60)
    );
    println!(
        "Au-dessus de 65 : {}",
        compter_au_dessus(&scores, 65)
    );
    println!("Scores conservés : {}", scores.len());
}
