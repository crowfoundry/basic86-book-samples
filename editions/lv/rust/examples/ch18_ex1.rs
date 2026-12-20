fn main() {
    let mut cepumi = 20;
    let mut dienas = 0;
    loop {
        if cepumi < 3 {
            break;
        }
        cepumi -= 3;
        dienas += 1;
    }
    println!(
        "{dienas} cepumu dienas, {cepumi} paliek pāri"
    );
}
