fn storst(lista: &Vec<u32>) -> &u32 {
    let mut basta = 0;
    for i in 0..lista.len() {
        if lista[i] > lista[basta] {
            basta = i;
        }
    }
    &lista[basta]
}

fn main() {
    let hopp: Vec<u32> = vec![112, 139, 125];
    let rekord = storst(&hopp);
    println!("Options rekordhopp: {rekord} cm");
}
