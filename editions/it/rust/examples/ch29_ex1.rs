fn conta_byte(testo: &String) -> usize {
    testo.len()
}

fn main() {
    let nome = String::from("Option");
    let n = conta_byte(&nome);
    println!("{nome} ha {n} byte.");
}
