fn cena_centos(glazes: i32) -> i32 {
    let mut cena = glazes * 60;
    if glazes >= 4 {
        cena -= 30;
    }
    cena
}

fn main() {
    println!("Glāzes  Cena");
    for glazes in 1..=6 {
        let p = cena_centos(glazes);
        let centi = p % 100;
        if centi < 10 {
            println!("{glazes}       {},0{} EUR",
                p / 100, centi);
        } else {
            println!("{glazes}       {},{} EUR",
                p / 100, centi);
        }
    }
}
