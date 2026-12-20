fn main() {
    let temperaturas = [4, 7, 6, 9, 12, 10, 8];
    println!("Pirmdiena: {} grādi", temperaturas[0]);
    println!("Svētdiena: {} grādi", temperaturas[6]);
    println!(
        "Pierakstītas dienas: {}",
        temperaturas.len(),
    );
}
