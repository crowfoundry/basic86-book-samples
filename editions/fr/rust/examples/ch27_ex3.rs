#[derive(Debug)]
struct Point {
    x: i32,
    y: i32,
}

fn main() {
    let biscuit = Point { x: 3, y: -2 };
    println!("Option flaire un biscuit en {:?}",
        biscuit);
}
