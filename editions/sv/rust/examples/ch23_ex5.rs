fn main() {
    let t = 31;
    match t {
        n if n < 0 => println!("{n}: is på dammen"),
        0 => println!("0: precis noll grader"),
        n if n > 25 =>
            println!("{n}: för varmt för Option"),
        n => println!("{n}: bra promenadväder"),
    }
}
