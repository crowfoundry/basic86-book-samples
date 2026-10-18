struct Stall {
    cups: u32,
    cash: u32,
    sold: u32,
}

fn sell(stall: &mut Stall, wanted: u32, price: u32) {
    if wanted <= stall.cups {
        stall.cups -= wanted;
        stall.cash += wanted * price;
        stall.sold += wanted;
        println!("Sold {wanted} cups");
    } else {
        println!(
            "Only {} cups left, can't sell {wanted}",
            stall.cups
        );
    }
}

fn restock(stall: &mut Stall, cups: u32, cost: u32) {
    if cost <= stall.cash {
        stall.cups += cups;
        stall.cash -= cost;
        println!("Restocked {cups} cups for {cost} c");
    } else {
        println!("Not enough cash to restock");
    }
}

fn main() {
    let mut stall = Stall {
        cups: 10,
        cash: 0,
        sold: 0,
    };
    sell(&mut stall, 4, 50);
    sell(&mut stall, 3, 50);
    sell(&mut stall, 5, 50);
    restock(&mut stall, 12, 400);
    restock(&mut stall, 12, 300);
    sell(&mut stall, 5, 50);
    sell(&mut stall, 6, 50);
    println!("Cups left: {}", stall.cups);
    println!("Cups sold: {}", stall.sold);
    println!("Cash: {} c", stall.cash);
}
