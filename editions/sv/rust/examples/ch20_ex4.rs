fn main() {
    let storlek = 4;
    for rad in 1..=storlek {
        for _ in 0..storlek - rad {
            print!(" ");
        }
        for _ in 0..rad {
            print!("*");
        }
        println!();
    }
}
