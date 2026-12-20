fn stegen(borjan: u64) -> u64 {
    let mut n = borjan;
    let mut antal = 0;
    while n != 1 {
        if n % 2 == 0 {
            n /= 2;
        } else {
            n = 3 * n + 1;
        }
        antal += 1;
    }
    antal
}

fn main() {
    println!("6 behöver {} steg", stegen(6));
    println!("27 behöver {} steg", stegen(27));
}
