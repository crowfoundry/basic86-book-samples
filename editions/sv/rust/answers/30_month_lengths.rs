fn main() {
    let mut ar = 0;
    for manad in 1..=12 {
        let dagar = match manad {
            2 => 28,
            4 | 6 | 9 | 11 => 30,
            _ => 31,
        };
        println!("Månad {manad}: {dagar} dagar");
        ar += dagar;
    }
    println!("Ett år: {ar} dagar");
}
