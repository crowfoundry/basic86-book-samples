fn main() {
    let mut prezzi: Vec<u32> = vec![120, 85, 240];
    let primo = &prezzi[0];
    prezzi.push(99);
    println!("Il primo prezzo è {primo}");
}
