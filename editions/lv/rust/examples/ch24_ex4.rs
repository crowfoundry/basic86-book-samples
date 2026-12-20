fn main() {
    let mut cepumi = [3, 3, 3, 3];
    cepumi[2] = 0;
    cepumi[3] += 2;
    for i in 0..cepumi.len() {
        println!("Bļoda {}: {} cepumi",
            i + 1, cepumi[i]);
    }
}
