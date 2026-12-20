// UPPGIFT: Spilldetektiven
// POÄNG: 15
// BOK: 34
// MÅL: Det här programmet får panik: 15! får inte plats i en i32. Hitta rätt
// typ så att båda raderna skrivs ut.
// FÖRVÄNTAT:
// 10! = 3628800
// 15! = 1307674368000
// SLUT
fn fakultet(n: i32) -> i32 {
    let mut resultat = 1;
    for i in 1..=n {
        resultat *= i;
    }
    resultat
}

fn main() {
    println!("10! = {}", fakultet(10));
    println!("15! = {}", fakultet(15));
}
