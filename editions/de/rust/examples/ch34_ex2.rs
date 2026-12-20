fn ist_ungerade(n: i32) -> bool {
    n % 2 != 0
}

fn main() {
    for n in 0..5 {
        println!("{n} ist ungerade: {}",
            ist_ungerade(n));
    }
}
