#[derive(Debug)]
struct Punto {
    x: i32,
    y: i32,
}

fn main() {
    let galleta = Punto { x: 3, y: -2 };
    println!("Option huele una galleta en {:?}",
        galleta);
}
