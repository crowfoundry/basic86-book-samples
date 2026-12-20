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
    if let Some(i) = buscar(&taquillas, 27) {
        println!("El 27 está en la posición {i}.");
    } else {
        println!("No hay 27.");
    }
    let cinco = buscar(&taquillas, 5).unwrap_or(99);
    println!("Posición del 5, o 99: {cinco}");
}
