fn pastaigas_atskaite(
    suns: &str,
    minutes: i32,
    pelkes: i32,
) {
    println!(
        "{} staigāja {} minūtes un atrada {} peļķes.",
        suns, minutes, pelkes
    );
}

fn main() {
    pastaigas_atskaite("Opcija", 25, 3);
    pastaigas_atskaite("Opcija", 40, 7);
}
