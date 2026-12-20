fn endquersumme(anfang: u64) -> u64 {
    let mut n = anfang;
    while n >= 10 {
        let mut summe = 0;
        for c in n.to_string().chars() {
            summe += c as u64 - '0' as u64;
        }
        n = summe;
    }
    n
}

fn main() {
    println!("1986 -> {}", endquersumme(1986));
}
