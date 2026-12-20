fn zvaigznes(skaits: i32) {
    for _ in 0..skaits {
        print!("*");
    }
    println!();
}

fn main() {
    for rinda in 1..=3 {
        zvaigznes(rinda);
    }
    zvaigznes(5);
}
