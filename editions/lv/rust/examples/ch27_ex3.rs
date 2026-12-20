#[derive(Debug)]
struct Punkts {
    x: i32,
    y: i32,
}

fn main() {
    let cepums = Punkts { x: 3, y: -2 };
    println!("Opcija saož cepumu punktā {:?}",
        cepums);
}
