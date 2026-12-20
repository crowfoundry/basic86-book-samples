fn izdot_monetas(daudzums: u32, monete: u32) -> u32 {
    let skaits = daudzums / monete;
    if skaits > 0 {
        println!("  {skaits} x {monete} c");
    }
    daudzums % monete
}

fn main() {
    let cena = 60;
    let samaksats = 200;
    let mut izdodamais = samaksats - cena;
    println!("Jāizdod: {izdodamais} c");
    izdodamais = izdot_monetas(izdodamais, 100);
    izdodamais = izdot_monetas(izdodamais, 50);
    izdodamais = izdot_monetas(izdodamais, 20);
    izdodamais = izdot_monetas(izdodamais, 10);
    println!("Paliek: {izdodamais} c");
}
