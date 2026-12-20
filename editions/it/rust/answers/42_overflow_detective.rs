fn fattoriale(n: i64) -> i64 {
    let mut risultato: i64 = 1;
    for i in 1..=n {
        risultato *= i;
    }
    risultato
}

fn main() {
    println!("10! = {}", fattoriale(10));
    println!("15! = {}", fattoriale(15));
}
