fn buscar(lista: &Vec<u32>, n: u32) -> Option<usize> {
    for i in 0..lista.len() {
        if lista[i] == n {
            return Some(i);
        }
    }
    None
}

fn main() {
    let taquillas: Vec<u32> = vec![14, 9, 27];
    match buscar(&taquillas, 9) {
        Some(i) => println!("Taquilla 9: índice {i}"),
        None => println!("No hay taquilla 9."),
    }
    match buscar(&taquillas, 5) {
        Some(i) => println!("La 5 está en el {i}."),
        None => println!("No hay taquilla 5."),
    }
}
