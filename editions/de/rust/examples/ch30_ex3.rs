fn main() {
    let mut preise: Vec<u32> = vec![120, 85, 240];
    for p in &mut preise {
        *p = *p * 9 / 10;
    }
    for p in &preise {
        println!("{p} Cent");
    }
}
