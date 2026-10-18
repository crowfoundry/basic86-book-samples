fn main() {
    let size = 4;
    for row in 1..=size {
        for _ in 0..size - row {
            print!(" ");
        }
        for _ in 0..2 * row - 1 {
            print!("*");
        }
        println!();
    }
    for row in 1..size {
        for _ in 0..row {
            print!(" ");
        }
        for _ in 0..2 * (size - row) - 1 {
            print!("*");
        }
        println!();
    }
}
