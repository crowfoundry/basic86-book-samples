use std::io;

fn main() {
    let mut rindina = String::new();
    io::stdin().read_line(&mut rindina).unwrap();
    let skaits: u32 = rindina.trim().parse().unwrap();
    let mut kopa = 0;
    let mut dargakais = 0;
    for prece in 1..=skaits {
        let mut cenas_rindina = String::new();
        io::stdin()
            .read_line(&mut cenas_rindina)
            .unwrap();
        let cena: u32 =
            cenas_rindina.trim().parse().unwrap();
        println!("{prece}. prece: {cena} c");
        kopa += cena;
        if cena > dargakais {
            dargakais = cena;
        }
    }
    println!("Kopā: {kopa} c");
    println!("Dārgākā: {dargakais} c");
    println!("Vidēji: {} c", kopa / skaits);
}
