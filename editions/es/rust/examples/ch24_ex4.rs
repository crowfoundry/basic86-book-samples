fn main() {
    let mut galletas = [3, 3, 3, 3];
    galletas[2] = 0;
    galletas[3] += 2;
    for i in 0..galletas.len() {
        println!("Comedero {}: {} galletas",
            i + 1, galletas[i]);
    }
}
