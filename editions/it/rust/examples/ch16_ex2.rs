fn main() {
    let temperatura = 17;
    let piove = true;
    if temperatura < 10 {
        println!("Cappotto.");
    } else if piove && temperatura < 18 {
        println!("Ombrello e maglione.");
    } else if piove {
        println!("Solo l'ombrello.");
    } else {
        println!("Vai e basta.");
    }
}
