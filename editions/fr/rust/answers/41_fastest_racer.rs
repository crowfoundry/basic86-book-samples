struct Participant {
    nom: String,
    scores: Vec<u32>,
}

fn total(participant: &Participant) -> u32 {
    let mut somme = 0;
    for s in &participant.scores {
        somme += *s;
    }
    somme
}

fn plus_rapide<'a>(
    a: &'a Participant,
    b: &'a Participant,
) -> &'a Participant {
    if total(a) >= total(b) { a } else { b }
}

fn main() {
    let lina = Participant {
        nom: String::from("Lina"),
        scores: vec![41, 47, 52],
    };
    let gus = Participant {
        nom: String::from("Gus"),
        scores: vec![50, 44, 49],
    };
    let pia = Participant {
        nom: String::from("Pia"),
        scores: vec![38, 55, 51],
    };
    let benny = Participant {
        nom: String::from("Benny"),
        scores: vec![60, 30, 45],
    };
    let premier = plus_rapide(&lina, &gus);
    let deuxieme = plus_rapide(&pia, &benny);
    println!("Demi-finale 1 : {} ({})",
        premier.nom, total(premier));
    println!("Demi-finale 2 : {} ({})",
        deuxieme.nom, total(deuxieme));
    let champion = plus_rapide(premier, deuxieme);
    println!("Finale gagnée par {} avec {} mots",
        champion.nom, total(champion));
}
