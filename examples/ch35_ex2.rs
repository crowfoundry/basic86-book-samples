fn give_coins(amount: u32, coin: u32) -> u32 {
    let count = amount / coin;
    if count > 0 {
        println!("  {count} x {coin} c");
    }
    amount % coin
}

fn main() {
    let price = 60;
    let paid = 200;
    let mut change = paid - price;
    println!("Change: {change} c");
    change = give_coins(change, 100);
    change = give_coins(change, 50);
    change = give_coins(change, 20);
    change = give_coins(change, 10);
    println!("Left: {change} c");
}
