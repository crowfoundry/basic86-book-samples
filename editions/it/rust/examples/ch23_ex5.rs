fn main() {
    let t = 31;
    match t {
        n if n < 0 =>
            println!("{n}: lo stagno è ghiacciato"),
        0 => println!("0: zero spaccato"),
        n if n > 25 =>
            println!("{n}: troppo caldo per Option"),
        n => println!("{n}: giornata da passeggiata"),
    }
}
