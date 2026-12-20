fn est_impair(n: i32) -> bool {
    n % 2 != 0
}

fn main() {
    for n in 0..5 {
        println!("{n} est impair : {}", est_impair(n));
    }
}
