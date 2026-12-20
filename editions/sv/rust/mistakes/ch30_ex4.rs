fn main() {
    let mut priser: Vec<u32> = vec![120, 85, 240];
    let forsta = &priser[0];
    priser.push(99);
    println!("Det första priset är {forsta}");
}
