fn lielakais(saraksts: &Vec<u32>) -> &u32 {
    let mut labakais = 0;
    for i in 0..saraksts.len() {
        if saraksts[i] > saraksts[labakais] {
            labakais = i;
        }
    }
    &saraksts[labakais]
}

fn main() {
    let lecieni: Vec<u32> = vec![112, 139, 125];
    let rekords = lielakais(&lecieni);
    println!("Opcijas rekordlēciens: {rekords} cm");
}
