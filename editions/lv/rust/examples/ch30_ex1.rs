struct Dalibnieks {
    vards: String,
    vecums: u32,
}

fn dzimsanas_diena(dalibnieks: &mut Dalibnieks) {
    dalibnieks.vecums += 1;
}

fn main() {
    let mut guss = Dalibnieks {
        vards: String::from("Guss"),
        vecums: 12,
    };
    dzimsanas_diena(&mut guss);
    dzimsanas_diena(&mut guss);
    println!("{} tagad ir {} gadi.",
        guss.vards, guss.vecums);
}
