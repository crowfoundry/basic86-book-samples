struct Medlem {
    namn: String,
    uppgifter: u32,
}

fn beskriv(medlem: &Medlem) {
    println!("{} har löst {} uppgifter.",
        medlem.namn, medlem.uppgifter);
}

fn main() {
    let lina = Medlem {
        namn: String::from("Lina"),
        uppgifter: 31,
    };
    beskriv(&lina);
    beskriv(&lina);
    println!("Kortet ligger kvar i lådan: {}",
        lina.namn);
}
