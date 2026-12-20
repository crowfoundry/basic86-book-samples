fn main() {
    for n in 1..=15 {
        if n % 15 == 0 {
            println!("tik-tak");
        } else if n % 3 == 0 {
            println!("tik");
        } else if n % 5 == 0 {
            println!("tak");
        } else {
            println!("{n}");
        }
    }
}
