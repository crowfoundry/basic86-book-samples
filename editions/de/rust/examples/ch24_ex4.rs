fn main() {
    let mut kekse = [3, 3, 3, 3];
    kekse[2] = 0;
    kekse[3] += 2;
    for i in 0..kekse.len() {
        println!("Napf {}: {} Kekse",
            i + 1, kekse[i]);
    }
}
