fn main() {
    let total = 754;
    let minutes = total / 60;
    let secondes = total % 60;
    println!("{} secondes font {} min {} s",
        total, minutes, secondes);
    let dernier_chiffre = total % 10;
    let sans_dernier = total / 10;
    println!("Dernier chiffre {}, le reste {}",
        dernier_chiffre, sans_dernier);
}
