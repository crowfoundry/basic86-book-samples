fn main() {
    let t = 31;
    match t {
        n if n < 0 =>
            println!("{n}: hielo en el estanque"),
        0 => println!("0: cero clavado"),
        n if n > 25 =>
            println!("{n}: mucho calor para Option"),
        n => println!("{n}: buen día para pasear"),
    }
}
