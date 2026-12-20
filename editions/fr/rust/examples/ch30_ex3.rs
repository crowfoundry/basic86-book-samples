fn main() {
    let mut liste_prix: Vec<u32> = vec![120, 85, 240];
    for p in &mut liste_prix {
        *p = *p * 9 / 10;
    }
    for p in &liste_prix {
        println!("{p} c");
    }
}
