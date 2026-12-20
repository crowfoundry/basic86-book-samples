fn main() {
    let izmers = 4;
    for rinda in 1..=izmers {
        for _ in 0..izmers - rinda {
            print!(" ");
        }
        for _ in 0..rinda {
            print!("*");
        }
        println!();
    }
}
