fn runden5(cent: u32) -> u32 {
    (cent + 2) / 5 * 5
}

fn main() {
    let koerbe: [u32; 4] = [118, 241, 99, 300];
    let mut bezahlt = 0;
    for gesamt in koerbe {
        let bezahlen = runden5(gesamt);
        println!("{gesamt} c -> zahle {bezahlen} c");
        bezahlt += bezahlen;
    }
    println!("Heute bezahlt: {bezahlt} c");
}
