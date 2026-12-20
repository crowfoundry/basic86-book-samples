fn main() {
    let t = 31;
    match t {
        n if n < 0 => println!("{n}: Teich gefroren"),
        0 => println!("0: genau null Grad"),
        n if n > 25 =>
            println!("{n}: zu heiß für Option"),
        n => println!("{n}: prima Gassiwetter"),
    }
}
