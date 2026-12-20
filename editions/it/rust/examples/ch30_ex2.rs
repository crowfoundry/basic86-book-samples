fn aggiungi_biscotti(ciotola: &mut u32, quanti: u32) {
    *ciotola += quanti;
}

fn main() {
    let mut ciotola: u32 = 3;
    aggiungi_biscotti(&mut ciotola, 2);
    aggiungi_biscotti(&mut ciotola, 4);
    println!("Biscotti nella ciotola: {ciotola}");
}
