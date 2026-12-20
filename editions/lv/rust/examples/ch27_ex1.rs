struct Dalibnieks {
    vards: String,
    vecums: u32,
    uzdevumi: u32,
}

fn main() {
    let laura = Dalibnieks {
        vards: String::from("Laura"),
        vecums: 12,
        uzdevumi: 27,
    };
    println!("{}: {} gadi, atrisināti {} uzdevumi.",
        laura.vards, laura.vecums, laura.uzdevumi);
}
