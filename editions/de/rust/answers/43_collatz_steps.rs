fn schritte(anfang: u64) -> u64 {
    let mut n = anfang;
    let mut anzahl = 0;
    while n != 1 {
        if n % 2 == 0 {
            n /= 2;
        } else {
            n = 3 * n + 1;
        }
        anzahl += 1;
    }
    anzahl
}

fn main() {
    println!("6 braucht {} Schritte", schritte(6));
    println!("27 braucht {} Schritte", schritte(27));
}
