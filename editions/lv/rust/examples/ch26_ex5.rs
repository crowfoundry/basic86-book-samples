use std::io;

fn main() {
    let mut kopa = 0;
    for diena in 1..=3 {
        let mut rindina = String::new();
        io::stdin().read_line(&mut rindina).unwrap();
        let cepumi: i32 =
            rindina.trim().parse().unwrap();
        println!("{diena}. diena: {cepumi} cepumi");
        kopa += cepumi;
    }
    println!("Kopā: {kopa}");
}
