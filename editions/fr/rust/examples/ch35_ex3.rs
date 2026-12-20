fn prix_centimes(verres: i32) -> i32 {
    let mut prix = verres * 60;
    if verres >= 4 {
        prix -= 30;
    }
    prix
}

fn main() {
    println!("Verres Prix");
    for verres in 1..=6 {
        let p = prix_centimes(verres);
        let centimes = p % 100;
        if centimes < 10 {
            println!("{verres}      {},0{} €",
                p / 100, centimes);
        } else {
            println!("{verres}      {},{} €",
                p / 100, centimes);
        }
    }
}
