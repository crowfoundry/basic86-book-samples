fn izdot(daudzums: u32, monete: u32) -> u32 {
    let skaits = daudzums / monete;
    if skaits > 0 {
        println!("{skaits} x {monete} centi");
    }
    daudzums % monete
}

fn main() {
    let mut atlicis = 87;
    atlicis = izdot(atlicis, 50);
    atlicis = izdot(atlicis, 20);
    atlicis = izdot(atlicis, 10);
    atlicis = izdot(atlicis, 5);
    atlicis = izdot(atlicis, 2);
    atlicis = izdot(atlicis, 1);
    println!("atlikumā: {atlicis}");
}
