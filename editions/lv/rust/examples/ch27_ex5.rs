struct Dalibnieks {
    vards: String,
    vecums: u32,
    uzdevumi: u32,
}

fn dzimsanas_diena(
    dalibnieks: Dalibnieks,
) -> Dalibnieks {
    let mut kartite = dalibnieks;
    kartite.vecums += 1;
    kartite
}

fn main() {
    let guss = Dalibnieks {
        vards: String::from("Guss"),
        vecums: 12,
        uzdevumi: 9,
    };
    let guss = dzimsanas_diena(guss);
    print!("{} svin dzimšanas dienu! ", guss.vards);
    println!("Tagad {} gadi, atrisināti {} uzdevumi.",
        guss.vecums, guss.uzdevumi);
}
