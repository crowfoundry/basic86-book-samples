fn main() {
    let mut inner = 0;
    for _row in 0..3 {
        for _col in 0..5 {
            inner += 1;
        }
    }
    println!("The inner block ran {inner} times.");
}
