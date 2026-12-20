// TASK: The lemonade stall
// POINTS: 25
// BOOK: 30
// GOAL: Finish sell() and restock(), which borrow the stall with &mut. A sale
// needs enough cups; a restock needs enough cash. Run the afternoon in
// main and print the cups left, cups sold and cash.
// EXPECT:
// Sold 4 cups
// Sold 3 cups
// Only 3 cups left, can't sell 5
// Not enough cash to restock
// Restocked 12 cups for 300 c
// Sold 5 cups
// Sold 6 cups
// Cups left: 4
// Cups sold: 18
// Cash: 600 c
// END
struct Stall {
    cups: u32,
    cash: u32,
    sold: u32,
}

fn sell(stall: &mut Stall, wanted: u32, price: u32) {
    // TODO: only sell when there are enough cups, and say so.
    stall.cups -= wanted;
    stall.cash += wanted * price;
    println!("Sold {wanted} cups");
}

// TODO: restock(stall, cups, cost)

fn main() {
    let mut stall = Stall { cups: 10, cash: 0, sold: 0 };
    sell(&mut stall, 4, 50);
    sell(&mut stall, 3, 50);
    // TODO: sell 5, restock 12 for 400 c, restock 12 for 300 c, sell 5, sell 6.
    println!("Cups left: {}", stall.cups);
    println!("Cups sold: {}", stall.sold);
    println!("Cash: {} c", stall.cash);
}
