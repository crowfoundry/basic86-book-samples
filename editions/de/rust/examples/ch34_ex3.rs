fn main() {
    let mut gesamt = 0;
    for tag in 1..=3 {
        let gefressen = tag * 2;
        gesamt += gefressen;
        println!(
            "Tag {}: {} gefressen, zusammen {}",
            tag, gefressen, gesamt
        );
    }
}
