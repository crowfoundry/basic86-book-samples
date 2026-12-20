fn main() {
    let mut interieur = 0;
    for _rangee in 0..3 {
        for _colonne in 0..5 {
            interieur += 1;
        }
    }
    println!(
        "Le bloc intérieur a tourné {interieur} fois."
    );
}
