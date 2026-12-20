fn main() {
    let mut cenas: Vec<u32> = vec![120, 85, 240];
    for p in &mut cenas {
        *p = *p * 9 / 10;
    }
    for p in &cenas {
        println!("{p} c");
    }
}
