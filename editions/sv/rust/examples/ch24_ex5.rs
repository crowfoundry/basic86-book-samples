fn main() {
    let mut hittade: Vec<u32> = Vec::new();
    for n in 1..=50 {
        if n % 7 == 0 {
            hittade.push(n);
        }
    }
    println!("Hittade {} tal.", hittade.len());
    println!("Det första är {} och det sista {}.",
        hittade[0], hittade[hittade.len() - 1]);
}
