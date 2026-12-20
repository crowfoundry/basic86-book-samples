fn main() {
    let mut produkt: i64 = 1;
    for alter in 30..40 {
        produkt *= alter;
    }
    println!("{produkt}");
}
