fn vajadzigas_krukas(
    glazes: i32,
    glazes_kruka: i32,
) -> i32 {
    // noapaļojam uz augšu:
    // arī pustukša krūka jāpagatavo
    (glazes + glazes_kruka - 1) / glazes_kruka
}

fn main() {
    let pern = 42;
    let sogad = pern + (pern + 3) / 4;
    println!("Gaidāmās glāzes: {sogad}");
    println!("Jāpagatavo krūkas: {}",
        vajadzigas_krukas(sogad, 8));
}
