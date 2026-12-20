fn factorial(n: i64) -> i64 {
    let mut resultado: i64 = 1;
    for i in 1..=n {
        resultado *= i;
    }
    resultado
}

fn main() {
    println!("10! = {}", factorial(10));
    println!("15! = {}", factorial(15));
}
