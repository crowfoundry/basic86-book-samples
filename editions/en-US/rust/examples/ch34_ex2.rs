fn is_odd(n: i32) -> bool {
    n % 2 != 0
}

fn main() {
    for n in 0..5 {
        println!("{n} is odd: {}", is_odd(n));
    }
}
