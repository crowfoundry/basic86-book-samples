use std::io;

fn main() {
    let mut totalt = 0;
    for dag in 1..=3 {
        let mut textrad = String::new();
        io::stdin().read_line(&mut textrad).unwrap();
        let kex: i32 =
            textrad.trim().parse().unwrap();
        println!("Dag {dag}: {kex} kex");
        totalt += kex;
    }
    println!("Totalt: {totalt}");
}
