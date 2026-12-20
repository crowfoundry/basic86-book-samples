fn prezzo_centesimi(bicchieri: i32) -> i32 {
    let mut prezzo = bicchieri * 60;
    if bicchieri >= 4 {
        prezzo -= 30;
    }
    prezzo
}

fn main() {
    println!("Bicchieri  Prezzo");
    for bicchieri in 1..=6 {
        let p = prezzo_centesimi(bicchieri);
        let centesimi = p % 100;
        if centesimi < 10 {
            println!("{bicchieri}          {},0{} €",
                p / 100, centesimi);
        } else {
            println!("{bicchieri}          {},{} €",
                p / 100, centesimi);
        }
    }
}
