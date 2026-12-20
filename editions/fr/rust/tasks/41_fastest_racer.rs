// DÉFI: Le concours de frappe
// POINTS: 25
// LIVRE: 33
// BUT: Quatre membres du club tapent des mots au clavier. Chaque manche dure
// une minute. Le score est le nombre de mots tapés pendant cette minute.
// Écris plus_rapide<'a>(a, b) -> &'a Participant pour choisir qui a tapé
// le plus de mots en trois manches. À égalité, choisis le premier. Joue
// deux demi-finales puis la finale. Affiche chaque gagnant et son total.
// ATTENDU:
// Demi-finale 1 : Gus (143)
// Demi-finale 2 : Pia (144)
// Finale gagnée par Pia avec 144 mots
// FIN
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

// TODO: fn plus_rapide<'a>(a: &'a Participant, b: &'a Participant) -> &'a Participant

fn main() {
    let lina = Participant { nom: String::from("Lina"), scores: vec![41, 47, 52] };
    let gus = Participant { nom: String::from("Gus"), scores: vec![50, 44, 49] };
    let pia = Participant { nom: String::from("Pia"), scores: vec![38, 55, 51] };
    let benny = Participant { nom: String::from("Benny"), scores: vec![60, 30, 45] };
    println!("{} {} {} {}", total(&lina), total(&gus), total(&pia), total(&benny));
    println!("{} {} {} {}", lina.nom, gus.nom, pia.nom, benny.nom);
}
