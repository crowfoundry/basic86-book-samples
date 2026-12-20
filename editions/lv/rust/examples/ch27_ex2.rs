struct Dalibnieks {
    vards: String,
    vecums: u32,
    uzdevumi: u32,
}

fn main() {
    let mut oskars = Dalibnieks {
        vards: String::from("Oskars"),
        vecums: 12,
        uzdevumi: 25,
    };
    oskars.uzdevumi += 3;
    oskars.vards.push_str(" Rūsiņš");
    println!("{}: {} uzdevumi",
        oskars.vards, oskars.uzdevumi);
}
