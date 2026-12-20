fn ar_udda(n: i32) -> bool {
    n % 2 != 0
}

fn main() {
    for n in 0..5 {
        println!("{n} är udda: {}", ar_udda(n));
    }
}
