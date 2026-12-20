use std::io;

fn le_plus_cher(liste_prix: &Vec<u32>) -> Option<u32> {
    if liste_prix.is_empty() {
        return None;
    }
    let mut sommet = liste_prix[0];
    for p in liste_prix {
        if *p > sommet {
            sommet = *p;
        }
    }
    Some(sommet)
}

fn main() {
    let mut liste_prix: Vec<u32> = Vec::new();
    for n in 1..=6 {
        let mut ligne = String::new();
        io::stdin().read_line(&mut ligne).unwrap();
        match ligne.trim().parse::<u32>() {
            Ok(p) => liste_prix.push(p),
            Err(e) => {
                let mauvais = ligne.trim();
                print!("Ligne {n} : \"{mauvais}\" ");
                println!("n'est pas un prix ({e})");
            }
        }
    }
    let mut total = 0;
    for p in &liste_prix {
        total += *p;
    }
    let nombre = liste_prix.len();
    println!("{nombre} prix, total {total} c");
    match le_plus_cher(&liste_prix) {
        Some(p) => println!("Le plus cher : {p} c"),
        None => println!("Aucun prix"),
    }
}
