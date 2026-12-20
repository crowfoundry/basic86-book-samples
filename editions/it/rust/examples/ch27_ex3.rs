#[derive(Debug)]
struct Punto {
    x: i32,
    y: i32,
}

fn main() {
    let biscotto = Punto { x: 3, y: -2 };
    println!("Option sente un biscotto in {:?}",
        biscotto);
}
