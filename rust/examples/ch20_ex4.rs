fn main() {
    let size = 4;
    for row in 1..=size {
        for _ in 0..size - row {
            print!(" ");
        }
        for _ in 0..row {
            print!("*");
        }
        println!();
    }
}
