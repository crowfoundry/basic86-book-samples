use std::io;

fn main() {
    let mut total = 0;
    for jour in 1..=3 {
        let mut ligne = String::new();
        io::stdin().read_line(&mut ligne).unwrap();
        let biscuits: i32 =
            ligne.trim().parse().unwrap();
        println!("Jour {jour} : {biscuits} biscuits");
        total += biscuits;
    }
    println!("Total : {total}");
}
