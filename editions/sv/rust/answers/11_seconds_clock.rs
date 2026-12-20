fn main() {
    let totalt = 100000;
    let dagar = totalt / 86400;
    let timmar = totalt % 86400 / 3600;
    let minuter = totalt % 3600 / 60;
    let sekunder = totalt % 60;
    println!("{totalt} sekunder är");
    println!(
        "{} dygn, {} h, {} min och {} s",
        dagar, timmar, minuter, sekunder
    );
}
