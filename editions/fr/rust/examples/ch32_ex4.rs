fn trouver(liste: &Vec<u32>, n: u32) -> Option<usize> {
    for i in 0..liste.len() {
        if liste[i] == n {
            return Some(i);
        }
    }
    None
}

fn main() {
    let casiers: Vec<u32> = vec![14, 9, 27];
    match trouver(&casiers, 9) {
        Some(i) => println!("Casier 9 : place {i}."),
        None => println!("Pas de casier 9."),
    }
    match trouver(&casiers, 5) {
        Some(i) => println!("Casier 5 : place {i}."),
        None => println!("Pas de casier 5."),
    }
}
