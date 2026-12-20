fn factorielle(n: i64) -> i64 {
    let mut resultat: i64 = 1;
    for i in 1..=n {
        resultat *= i;
    }
    resultat
}

fn main() {
    println!("10! = {}", factorielle(10));
    println!("15! = {}", factorielle(15));
}
