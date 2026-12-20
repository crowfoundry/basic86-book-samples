fn main() {
    let mut priser: Vec<u32> = vec![120, 85, 240];
    for p in &mut priser {
        *p = *p * 9 / 10;
    }
    for p in &priser {
        println!("{p} c");
    }
}
