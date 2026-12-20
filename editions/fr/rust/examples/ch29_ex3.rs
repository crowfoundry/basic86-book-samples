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

fn main() {
    let scores: Vec<u32> = vec![41, 47, 52, 38];
    println!("Total : {}", total(&scores));
    println!("Record : {}", meilleur(&scores));
    println!("Courses faites : {}", scores.len());
}
