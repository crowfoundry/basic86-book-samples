fn main() {
    let t = 31;
    match t {
        n if n < 0 => println!("{n}: ice on the pond"),
        0 => println!("0: exactly freezing"),
        n if n > 25 =>
            println!("{n}: too hot for Option"),
        n => println!("{n}: a good day for a walk"),
    }
}
