fn ir_nepara(n: i32) -> bool {
    n % 2 != 0
}

fn main() {
    for n in 0..5 {
        println!("{n} ir nepāra: {}", ir_nepara(n));
    }
}
