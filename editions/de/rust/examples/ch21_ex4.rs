fn sterne(anzahl: i32) {
    for _ in 0..anzahl {
        print!("*");
    }
    println!();
}

fn main() {
    for reihe in 1..=3 {
        sterne(reihe);
    }
    sterne(5);
}
