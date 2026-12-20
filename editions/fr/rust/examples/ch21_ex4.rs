fn etoiles(nombre: i32) {
    for _ in 0..nombre {
        print!("*");
    }
    println!();
}

fn main() {
    for rangee in 1..=3 {
        etoiles(rangee);
    }
    etoiles(5);
}
