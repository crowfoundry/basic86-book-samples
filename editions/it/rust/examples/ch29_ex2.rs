fn main() {
    let avviso =
        String::from("Riunione sabato alle sei");
    let laura_legge = &avviso;
    let oskar_legge = &avviso;
    let gus_legge = &avviso;
    println!("{laura_legge}");
    println!("{} byte per Oskar",
        oskar_legge.len());
    println!("Gus dice: {gus_legge}!");
}
