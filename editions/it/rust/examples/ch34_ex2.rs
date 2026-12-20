fn e_dispari(n: i32) -> bool {
    n % 2 != 0
}

fn main() {
    for n in 0..5 {
        println!("{n} è dispari: {}", e_dispari(n));
    }
}
