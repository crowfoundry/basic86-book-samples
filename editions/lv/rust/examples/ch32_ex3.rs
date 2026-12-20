enum Maksajums {
    Centi(u32),
    Poga,
}

fn aprakstit(p: Maksajums) {
    match p {
        Maksajums::Centi(n) if n >= 100 => {
            println!("{n} c: liela monēta!");
        }
        Maksajums::Centi(n) => println!("{n} c"),
        Maksajums::Poga => println!("Poga!"),
    }
}

fn main() {
    aprakstit(Maksajums::Centi(20));
    aprakstit(Maksajums::Poga);
    aprakstit(Maksajums::Centi(200));
}
