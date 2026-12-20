fn main() {
    let t = 31;
    match t {
        n if n < 0 => println!("{n} : étang gelé"),
        0 => println!("0 : pile le point de gel"),
        n if n > 25 =>
            println!("{n} : trop chaud pour Option"),
        n => println!("{n} : un temps à se promener"),
    }
}
