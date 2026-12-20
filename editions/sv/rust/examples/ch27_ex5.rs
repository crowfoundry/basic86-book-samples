struct Medlem {
    namn: String,
    alder: u32,
    uppgifter: u32,
}

fn fodelsedag(medlem: Medlem) -> Medlem {
    let mut kort = medlem;
    kort.alder += 1;
    kort
}

fn main() {
    let gus = Medlem {
        namn: String::from("Gus"),
        alder: 12,
        uppgifter: 9,
    };
    let gus = fodelsedag(gus);
    print!("Grattis på födelsedagen, {}! ", gus.namn);
    println!("Nu {} år, med {} lösta uppgifter.",
        gus.alder, gus.uppgifter);
}
