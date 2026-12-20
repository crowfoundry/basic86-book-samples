fn ciparu_sakne(sakums: u64) -> u64 {
    let mut n = sakums;
    while n >= 10 {
        let mut summa = 0;
        while n > 0 {
            summa += n % 10;
            n /= 10;
        }
        n = summa;
    }
    n
}

fn main() {
    println!("86 -> {}", ciparu_sakne(86));
    println!("1986 -> {}", ciparu_sakne(1986));
    println!("2026 -> {}", ciparu_sakne(2026));
    println!("999999 -> {}", ciparu_sakne(999999));
}
