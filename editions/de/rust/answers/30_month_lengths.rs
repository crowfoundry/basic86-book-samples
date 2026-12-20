fn main() {
    let mut jahr = 0;
    for monat in 1..=12 {
        let tage = match monat {
            2 => 28,
            4 | 6 | 9 | 11 => 30,
            _ => 31,
        };
        println!("Monat {monat}: {tage} Tage");
        jahr += tage;
    }
    println!("Ein Jahr: {jahr} Tage");
}
