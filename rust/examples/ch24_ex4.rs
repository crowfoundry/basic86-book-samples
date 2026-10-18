fn main() {
    let mut biscuits = [3, 3, 3, 3];
    biscuits[2] = 0;
    biscuits[3] += 2;
    for i in 0..biscuits.len() {
        println!("Bowl {}: {} biscuits",
            i + 1, biscuits[i]);
    }
}
