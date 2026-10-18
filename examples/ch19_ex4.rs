fn main() {
    let mut even = 0;
    for n in 1..=20 {
        if n % 2 == 0 {
            even += 1;
        }
    }
    println!("Even numbers from 1 to 20: {even}");
}
