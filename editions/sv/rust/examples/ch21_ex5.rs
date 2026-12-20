// Skriver ut klubbens stjärnbanderoll.
// Bredden måste vara udda, annars försvinner
// stjärnan i mitten.
fn banderoll(bredd: i32) {
    for _ in 0..bredd {
        print!("*");
    }
    println!(); /* avsluta raden */
}

fn main() {
    banderoll(9); // 9 får plats i klubbfönstret
    // avstängd: för bred för ZM-801:s skärm
    // banderoll(80);
}
