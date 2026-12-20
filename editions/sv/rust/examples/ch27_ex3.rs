#[derive(Debug)]
struct Punkt {
    x: i32,
    y: i32,
}

fn main() {
    let kexet = Punkt { x: 3, y: -2 };
    println!("Option känner doften av kex vid {:?}",
        kexet);
}
