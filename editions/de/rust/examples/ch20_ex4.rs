fn main() {
    let groesse = 4;
    for zeile in 1..=groesse {
        for _ in 0..groesse - zeile {
            print!(" ");
        }
        for _ in 0..zeile {
            print!("*");
        }
        println!();
    }
}
