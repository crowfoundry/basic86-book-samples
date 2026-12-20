fn main() {
    let mut biscotti = [3, 3, 3, 3];
    biscotti[2] = 0;
    biscotti[3] += 2;
    for i in 0..biscotti.len() {
        println!("Ciotola {}: {} biscotti",
            i + 1, biscotti[i]);
    }
}
