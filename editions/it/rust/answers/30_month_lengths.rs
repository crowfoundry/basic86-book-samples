fn main() {
    let mut anno = 0;
    for mese in 1..=12 {
        let giorni = match mese {
            2 => 28,
            4 | 6 | 9 | 11 => 30,
            _ => 31,
        };
        println!("Mese {mese}: {giorni} giorni");
        anno += giorni;
    }
    println!("Un anno: {anno} giorni");
}
