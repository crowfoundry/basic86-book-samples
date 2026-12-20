fn trova(lista: &Vec<u32>, n: u32) -> Option<usize> {
    for i in 0..lista.len() {
        if lista[i] == n {
            return Some(i);
        }
    }
    None
}

fn main() {
    let armadietti: Vec<u32> = vec![14, 9, 27];
    match trova(&armadietti, 9) {
        Some(i) => println!("Il 9 è al posto {i}."),
        None => println!("Nessun armadietto 9."),
    }
    match trova(&armadietti, 5) {
        Some(i) => println!("Il 5 è al posto {i}."),
        None => println!("Nessun armadietto 5."),
    }
}
