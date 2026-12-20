use std::io;

fn main() {
    let mut rindina = String::new();
    io::stdin().read_line(&mut rindina).unwrap();
    let vecums: i32 = rindina.trim().parse().unwrap();
    println!("{}", vecums * 7);
}
