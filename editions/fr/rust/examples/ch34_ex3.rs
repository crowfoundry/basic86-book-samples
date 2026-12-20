fn main() {
    let mut total = 0;
    for jour in 1..=3 {
        let manges = jour * 2;
        total += manges;
        println!(
            "jour {} : {} mangés, total {}",
            jour, manges, total
        );
    }
}
