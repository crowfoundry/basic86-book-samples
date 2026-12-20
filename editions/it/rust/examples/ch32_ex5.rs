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
    if let Some(i) = trova(&armadietti, 27) {
        println!("Trovato il 27 al posto {i}.");
    } else {
        println!("Nessun 27.");
    }
    let cinque = trova(&armadietti, 5).unwrap_or(99);
    println!("Posto del 5, oppure 99: {cinque}");
}
