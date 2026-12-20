fn main() {
    let storlek = 4;
    for rad in 1..=storlek {
        for _ in 0..storlek - rad {
            print!(" ");
        }
        for _ in 0..2 * rad - 1 {
            print!("*");
        }
        println!();
    }
    for rad in 1..storlek {
        for _ in 0..rad {
            print!(" ");
        }
        for _ in 0..2 * (storlek - rad) - 1 {
            print!("*");
        }
        println!();
    }
}
