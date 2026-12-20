struct Dalibnieks {
    vards: String,
    uzdevumi: u32,
}

fn aprakstit(dalibnieks: &Dalibnieks) {
    println!("{} atrisināja uzdevumus: {}.",
        dalibnieks.vards, dalibnieks.uzdevumi);
}

fn main() {
    let lina = Dalibnieks {
        vards: String::from("Līna"),
        uzdevumi: 31,
    };
    aprakstit(&lina);
    aprakstit(&lina);
    println!("Kartīte joprojām ir kastē: {}",
        lina.vards);
}
