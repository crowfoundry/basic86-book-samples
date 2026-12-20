fn round5(cents: u32) -> u32 {
    (cents + 2) / 5 * 5
}

fn main() {
    let baskets: [u32; 4] = [118, 241, 99, 300];
    let mut paid = 0;
    for total in baskets {
        let pay = round5(total);
        println!("{total} c -> pay {pay} c");
        paid += pay;
    }
    println!("Paid today: {paid} c");
}
