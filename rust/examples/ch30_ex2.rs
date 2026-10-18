fn add_biscuits(bowl: &mut u32, how_many: u32) {
    *bowl += how_many;
}

fn main() {
    let mut bowl: u32 = 3;
    add_biscuits(&mut bowl, 2);
    add_biscuits(&mut bowl, 4);
    println!("Biscuits in the bowl: {bowl}");
}
