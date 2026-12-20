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
    if let Some(i) = trouver(&casiers, 27) {
        println!("27 trouvé à la position {i}.");
    } else {
        println!("Pas de 27.");
    }
    let cinq = trouver(&casiers, 5).unwrap_or(99);
    println!("Position de 5, ou 99 : {cinq}");
}
