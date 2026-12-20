fn main() {
    let mut cenas: Vec<u32> = vec![120, 85, 240];
    let pirmais = &cenas[0];
    cenas.push(99);
    println!("Pirmā cena ir {pirmais}");
}
