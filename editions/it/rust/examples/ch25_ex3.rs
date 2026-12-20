fn main() {
    let frase = String::from("Option va nel bosco");
    let mut conta = 0;
    for c in frase.chars() {
        if c == 'o' {
            conta += 1;
        }
    }
    println!("La lettera o compare {conta} volte.");
}
