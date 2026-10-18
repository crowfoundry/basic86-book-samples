// TASK: Change machine
// POINTS: 20
// BOOK: 35
// GOAL: Give 87 cents in as few coins as possible (50, 20, 10, 5, 2, 1). Print
// only the coins that are used, then what is left.
// EXPECT:
// 1 x 50 cents
// 1 x 20 cents
// 1 x 10 cents
// 1 x 5 cents
// 1 x 2 cents
// left over: 0
// END
fn give(amount: u32, coin: u32) -> u32 {
    let count = amount / coin;
    println!("{count} x {coin} cents");
    amount % coin
}

fn main() {
    let mut left = 87;
    left = give(left, 50);
    println!("left over: {left}");
}
