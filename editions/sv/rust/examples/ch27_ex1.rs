struct Medlem {
    namn: String,
    alder: u32,
    uppgifter: u32,
}

fn main() {
    let laura = Medlem {
        namn: String::from("Laura"),
        alder: 12,
        uppgifter: 27,
    };
    println!("{} är {} och har löst {} uppgifter.",
        laura.namn, laura.alder, laura.uppgifter);
}
