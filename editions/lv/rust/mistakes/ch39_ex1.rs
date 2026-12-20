fn ciparu_sakne(sakums: u64) -> u64 {
    let mut n = sakums;
    while n >= 10 {
        let mut summa = 0;
        for c in n.to_string().chars() {
            summa += c as u64 - '0' as u64;
        }
        n = summa;
    }
    n
}

fn main() {
    println!("1986 -> {}", ciparu_sakne(1986));
}
