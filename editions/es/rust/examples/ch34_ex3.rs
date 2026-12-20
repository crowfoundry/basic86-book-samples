fn main() {
    let mut total = 0;
    for dia in 1..=3 {
        let comidas = dia * 2;
        total += comidas;
        println!(
            "día {dia}: comió {comidas}, total {total}"
        );
    }
}
