fn bilan_promenade(
    chien: &str, minutes: i32, flaques: i32,
) {
    println!(
        "{} a marché {} minutes et trouvé {} flaques.",
        chien, minutes, flaques
    );
}

fn main() {
    bilan_promenade("Option", 25, 3);
    bilan_promenade("Option", 40, 7);
}
