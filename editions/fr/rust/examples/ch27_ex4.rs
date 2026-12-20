struct Participant {
    nom: String,
    scores: Vec<u32>,
}

fn main() {
    let mut lina = Participant {
        nom: String::from("Lina"),
        scores: Vec::new(),
    };
    lina.scores.push(41);
    lina.scores.push(47);
    lina.scores.push(52);
    let mut meilleur = 0;
    for i in 0..lina.scores.len() {
        if lina.scores[i] > meilleur {
            meilleur = lina.scores[i];
        }
    }
    println!(
        "{} : {} manches. Record : {} mots/min.",
        lina.nom, lina.scores.len(), meilleur
    );
}
