fn fakultaet(n: i64) -> i64 {
    let mut ergebnis: i64 = 1;
    for i in 1..=n {
        ergebnis *= i;
    }
    ergebnis
}

fn main() {
    println!("10! = {}", fakultaet(10));
    println!("15! = {}", fakultaet(15));
}
