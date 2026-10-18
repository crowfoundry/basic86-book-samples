fn give(amount: u32, coin: u32) -> u32 {
    let count = amount / coin;
    if count > 0 {
        println!("{count} x {coin} cents");
    }
    amount % coin
}

fn main() {
    let mut left = 87;
    left = give(left, 50);
    left = give(left, 20);
    left = give(left, 10);
    left = give(left, 5);
    left = give(left, 2);
    left = give(left, 1);
    println!("left over: {left}");
}
