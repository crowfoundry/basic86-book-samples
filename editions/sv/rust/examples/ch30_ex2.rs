fn lagg_till_kex(skal: &mut u32, hur_manga: u32) {
    *skal += hur_manga;
}

fn main() {
    let mut skal: u32 = 3;
    lagg_till_kex(&mut skal, 2);
    lagg_till_kex(&mut skal, 4);
    println!("Kex i skålen: {skal}");
}
