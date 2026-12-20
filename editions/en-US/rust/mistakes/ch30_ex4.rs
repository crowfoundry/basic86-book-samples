fn main() {
    let mut prices: Vec<u32> = vec![120, 85, 240];
    let first = &prices[0];
    prices.push(99);
    println!("The first price is {first}");
}
