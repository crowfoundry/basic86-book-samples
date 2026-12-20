fn main() {
    let mut preise: Vec<u32> = vec![120, 85, 240];
    let erster = &preise[0];
    preise.push(99);
    println!("Der erste Preis ist {erster}");
}
