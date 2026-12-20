fn main() {
    let mut produkt: i64 = 1;
    for alder in 30..40 {
        produkt *= alder;
    }
    println!("{produkt}");
}
