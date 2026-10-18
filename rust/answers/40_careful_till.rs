use std::io;

fn dearest(prices: &Vec<u32>) -> Option<u32> {
    if prices.is_empty() {
        return None;
    }
    let mut top = prices[0];
    for p in prices {
        if *p > top {
            top = *p;
        }
    }
    Some(top)
}

fn main() {
    let mut prices: Vec<u32> = Vec::new();
    for n in 1..=6 {
        let mut line = String::new();
        io::stdin().read_line(&mut line).unwrap();
        match line.trim().parse::<u32>() {
            Ok(p) => prices.push(p),
            Err(e) => {
                let bad = line.trim();
                print!("Line {n}: \"{bad}\" ");
                println!("is not a price ({e})");
            }
        }
    }
    let mut total = 0;
    for p in &prices {
        total += *p;
    }
    let count = prices.len();
    println!("{count} prices, total {total} c");
    match dearest(&prices) {
        Some(p) => println!("Dearest: {p} c"),
        None => println!("No prices at all"),
    }
}
