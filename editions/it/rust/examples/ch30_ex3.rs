fn main() {
    let mut prezzi: Vec<u32> = vec![120, 85, 240];
    for p in &mut prezzi {
        *p = *p * 9 / 10;
    }
    for p in &prezzi {
        println!("{p} cent");
    }
}
