fn main() {
    let cups = 8;
    let price = 60;
    let cup_cost = 5;
    let takings = cups * price;
    let costs = cups * cup_cost;
    let profit = takings - costs;
    println!("Takings {}, costs {}, profit {}",
        takings, costs, profit);
}
