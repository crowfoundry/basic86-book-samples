fn preis_cent(becher: i32) -> i32 {
    let mut preis = becher * 60;
    if becher >= 4 {
        preis -= 30;
    }
    preis
}

fn main() {
    println!("Becher  Preis");
    for becher in 1..=6 {
        let p = preis_cent(becher);
        let cent = p % 100;
        if cent < 10 {
            println!("{becher}       {},0{} €",
                p / 100, cent);
        } else {
            println!("{becher}       {},{} €",
                p / 100, cent);
        }
    }
}
