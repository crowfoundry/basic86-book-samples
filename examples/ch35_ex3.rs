fn price_cents(cups: i32) -> i32 {
    let mut price = cups * 60;
    if cups >= 4 {
        price -= 30;
    }
    price
}

fn main() {
    println!("Cups  Price");
    for cups in 1..=6 {
        let p = price_cents(cups);
        let cents = p % 100;
        if cents < 10 {
            println!("{cups}     {}.0{} EUR",
                p / 100, cents);
        } else {
            println!("{cups}     {}.{} EUR",
                p / 100, cents);
        }
    }
}
