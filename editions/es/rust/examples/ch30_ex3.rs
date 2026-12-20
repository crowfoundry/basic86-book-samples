fn main() {
    let mut precios: Vec<u32> = vec![120, 85, 240];
    for p in &mut precios {
        *p = *p * 9 / 10;
    }
    for p in &precios {
        println!("{p} c");
    }
}
