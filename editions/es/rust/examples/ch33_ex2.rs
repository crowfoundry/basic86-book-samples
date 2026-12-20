fn maximo(lista: &Vec<u32>) -> &u32 {
    let mut mejor = 0;
    for i in 0..lista.len() {
        if lista[i] > lista[mejor] {
            mejor = i;
        }
    }
    &lista[mejor]
}

fn main() {
    let saltos: Vec<u32> = vec![112, 139, 125];
    let record = maximo(&saltos);
    println!("Récord de salto de Option: {record} cm");
}
