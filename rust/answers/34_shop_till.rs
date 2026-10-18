use std::io;

fn main() {
    let mut line = String::new();
    io::stdin().read_line(&mut line).unwrap();
    let count: u32 = line.trim().parse().unwrap();
    let mut total = 0;
    let mut dearest = 0;
    for item in 1..=count {
        let mut price_line = String::new();
        io::stdin()
            .read_line(&mut price_line)
            .unwrap();
        let price: u32 =
            price_line.trim().parse().unwrap();
        println!("Item {item}: {price} c");
        total += price;
        if price > dearest {
            dearest = price;
        }
    }
    println!("Total: {total} c");
    println!("Dearest: {dearest} c");
    println!("Average: {} c", total / count);
}
