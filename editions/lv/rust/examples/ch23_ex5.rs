fn main() {
    let t = 31;
    match t {
        n if n < 0 => println!("{n}: dīķī ledus"),
        0 => println!("0: tieši nulle, sāk salt"),
        n if n > 25 =>
            println!("{n}: Opcijai par karstu"),
        n => println!("{n}: laba diena pastaigai"),
    }
}
