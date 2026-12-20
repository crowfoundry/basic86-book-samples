fn pris_i_cent(muggar: i32) -> i32 {
    let mut pris = muggar * 60;
    if muggar >= 4 {
        pris -= 30;
    }
    pris
}

fn main() {
    println!("Muggar  Pris");
    for muggar in 1..=6 {
        let p = pris_i_cent(muggar);
        let cent = p % 100;
        if cent < 10 {
            println!("{muggar}       {}.0{} EUR",
                p / 100, cent);
        } else {
            println!("{muggar}       {}.{} EUR",
                p / 100, cent);
        }
    }
}
