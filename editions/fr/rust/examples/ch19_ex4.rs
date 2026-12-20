fn main() {
    let mut pairs = 0;
    for n in 1..=20 {
        if n % 2 == 0 {
            pairs += 1;
        }
    }
    println!("Nombres pairs de 1 à 20 : {pairs}");
}
