fn main() {
    let izmers = 4;
    for rinda in 1..=izmers {
        for _ in 0..izmers - rinda {
            print!(" ");
        }
        for _ in 0..2 * rinda - 1 {
            print!("*");
        }
        println!();
    }
    for rinda in 1..izmers {
        for _ in 0..rinda {
            print!(" ");
        }
        for _ in 0..2 * (izmers - rinda) - 1 {
            print!("*");
        }
        println!();
    }
}
