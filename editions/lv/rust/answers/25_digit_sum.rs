fn ciparu_summa(sakums: u32) -> u32 {
    let mut n = sakums;
    let mut summa = 0;
    while n > 0 {
        summa += n % 10;
        n /= 10;
    }
    summa
}

fn main() {
    println!("1986: {}", ciparu_summa(1986));
    println!("2026: {}", ciparu_summa(2026));
    println!("99999: {}", ciparu_summa(99999));
}
