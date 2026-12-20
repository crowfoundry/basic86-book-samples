fn main() {
    let groesse = 4;
    for reihe in 1..=groesse {
        for _ in 0..groesse - reihe {
            print!(" ");
        }
        for _ in 0..2 * reihe - 1 {
            print!("*");
        }
        println!();
    }
    for reihe in 1..groesse {
        for _ in 0..reihe {
            print!(" ");
        }
        for _ in 0..2 * (groesse - reihe) - 1 {
            print!("*");
        }
        println!();
    }
}
