fn main() {
    let aushang =
        String::from("Clubtreffen am Freitag, 18 Uhr");
    let laura_liest = &aushang;
    let oskar_liest = &aushang;
    let gus_liest = &aushang;
    println!("{laura_liest}");
    println!("{} Bytes für Oskar",
        oskar_liest.len());
    println!("Gus sagt: {gus_liest}!");
}
