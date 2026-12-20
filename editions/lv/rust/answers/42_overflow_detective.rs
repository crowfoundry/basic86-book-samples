fn faktorials(n: i64) -> i64 {
    let mut rezultats: i64 = 1;
    for i in 1..=n {
        rezultats *= i;
    }
    rezultats
}

fn main() {
    println!("10! = {}", faktorials(10));
    println!("15! = {}", faktorials(15));
}
