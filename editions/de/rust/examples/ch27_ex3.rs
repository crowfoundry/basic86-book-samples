#[derive(Debug)]
struct Punkt {
    x: i32,
    y: i32,
}

fn main() {
    let keks = Punkt { x: 3, y: -2 };
    println!("Option riecht einen Keks bei {:?}",
        keks);
}
