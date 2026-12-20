fn stelle(conta: i32) {
    for _ in 0..conta {
        print!("*");
    }
    println!();
}

fn main() {
    for riga in 1..=3 {
        stelle(riga);
    }
    stelle(5);
}
