fn hitta(lista: &Vec<u32>, n: u32) -> Option<usize> {
    for i in 0..lista.len() {
        if lista[i] == n {
            return Some(i);
        }
    }
    None
}

fn main() {
    let skap: Vec<u32> = vec![14, 9, 27];
    if let Some(i) = hitta(&skap, 27) {
        println!("Hittade 27 på plats {i}.");
    } else {
        println!("Ingen 27:a.");
    }
    let fem = hitta(&skap, 5).unwrap_or(99);
    println!("Platsen för 5, eller 99: {fem}");
}
