fn main() {
    let misura = 4;
    for riga in 1..=misura {
        for _ in 0..misura - riga {
            print!(" ");
        }
        for _ in 0..riga {
            print!("*");
        }
        println!();
    }
}
