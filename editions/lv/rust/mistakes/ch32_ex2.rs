enum Luksofors {
    Sarkans,
    Dzeltens,
    Zals,
}

fn main() {
    let luksofors = Luksofors::Dzeltens;
    match luksofors {
        Luksofors::Sarkans => println!("Stāt"),
        Luksofors::Zals => println!("Brauc"),
    }
}
