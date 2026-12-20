fn finde(liste: &Vec<u32>, n: u32) -> Option<usize> {
    for i in 0..liste.len() {
        if liste[i] == n {
            return Some(i);
        }
    }
    None
}

fn main() {
    let spinde: Vec<u32> = vec![14, 9, 27];
    match finde(&spinde, 9) {
        Some(i) => println!("Spind 9 an Stelle {i}."),
        None => println!("Kein Spind 9."),
    }
    match finde(&spinde, 5) {
        Some(i) => println!("Spind 5 an Stelle {i}."),
        None => println!("Kein Spind 5."),
    }
}
