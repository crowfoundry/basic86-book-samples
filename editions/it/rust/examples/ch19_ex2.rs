fn main() {
    let mut n = 1;
    while n <= 3 {
        print!("{n} ");
        n += 1;
    }
    println!("(while)");
    for n in 1..=3 {
        print!("{n} ");
    }
    println!("(for)");
}
