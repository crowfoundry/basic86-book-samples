fn main() {
    let mut produkt: i32 = 1;
    for alder in 30..40 {
        produkt *= alder;
    }
    println!("{produkt}");
}
