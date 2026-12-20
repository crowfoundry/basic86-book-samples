struct Medlem {
    namn: String,
    alder: u32,
}

fn fodelsedag(medlem: &mut Medlem) {
    medlem.alder += 1;
}

fn main() {
    let mut gus = Medlem {
        namn: String::from("Gus"),
        alder: 12,
    };
    fodelsedag(&mut gus);
    fodelsedag(&mut gus);
    println!("{} är nu {}.", gus.namn, gus.alder);
}
