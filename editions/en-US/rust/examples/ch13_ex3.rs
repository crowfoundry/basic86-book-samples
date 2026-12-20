fn main() {
    let mut product: i64 = 1;
    for age in 30..40 {
        product *= age;
    }
    println!("{product}");
}
