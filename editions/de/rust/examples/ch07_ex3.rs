fn main() {
    let gassirunden = 2;
    let minuten = 25;
    let gesamt = gassirunden * minuten;
    println!("{} Runden sind {} Minuten.",
        gassirunden, gesamt);
    println!(
        "{gassirunden} Runden sind {gesamt} Minuten."
    );
}
