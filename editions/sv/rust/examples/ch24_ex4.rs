fn main() {
    let mut kex = [3, 3, 3, 3];
    kex[2] = 0;
    kex[3] += 2;
    for i in 0..kex.len() {
        println!("Skål {}: {} kex", i + 1, kex[i]);
    }
}
