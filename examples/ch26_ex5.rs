use std::io;

fn main() {
    let mut total = 0;
    for day in 1..=3 {
        let mut line = String::new();
        io::stdin().read_line(&mut line).unwrap();
        let biscuits: i32 =
            line.trim().parse().unwrap();
        println!("Day {day}: {biscuits} biscuits");
        total += biscuits;
    }
    println!("Total: {total}");
}
