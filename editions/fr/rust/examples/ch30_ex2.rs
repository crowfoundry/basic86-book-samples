fn ajouter_biscuits(gamelle: &mut u32, combien: u32) {
    *gamelle += combien;
}

fn main() {
    let mut gamelle: u32 = 3;
    ajouter_biscuits(&mut gamelle, 2);
    ajouter_biscuits(&mut gamelle, 4);
    println!("Biscuits dans la gamelle : {gamelle}");
}
