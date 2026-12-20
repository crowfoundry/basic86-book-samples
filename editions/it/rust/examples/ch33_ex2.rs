fn massimo(lista: &Vec<u32>) -> &u32 {
    let mut migliore = 0;
    for i in 0..lista.len() {
        if lista[i] > lista[migliore] {
            migliore = i;
        }
    }
    &lista[migliore]
}

fn main() {
    let salti: Vec<u32> = vec![112, 139, 125];
    let record = massimo(&salti);
    println!("Il salto record di Option: {record} cm");
}
