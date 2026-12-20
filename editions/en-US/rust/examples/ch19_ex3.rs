fn main() {
    let mut total = 0;
    for shelf in 1..=30 {
        total += shelf;
    }
    println!("Books on 30 shelves: {total}");
}
