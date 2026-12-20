fn main() {
    for n in 1..=15 {
        if n % 15 == 0 {
            println!("tick-tack");
        } else if n % 3 == 0 {
            println!("tick");
        } else if n % 5 == 0 {
            println!("tack");
        } else {
            println!("{n}");
        }
    }
}
