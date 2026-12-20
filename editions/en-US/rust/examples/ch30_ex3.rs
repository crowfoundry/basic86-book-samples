fn main() {
    let mut prices: Vec<u32> = vec![120, 85, 240];
    for p in &mut prices {
        *p = *p * 9 / 10;
    }
    for p in &prices {
        println!("{p} c");
    }
}
