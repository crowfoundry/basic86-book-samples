fn main() {
    let totalt = 754;
    let minuter = totalt / 60;
    let sekunder = totalt % 60;
    println!(
        "{totalt} s är {minuter} min {sekunder} s"
    );
    let sista_siffran = totalt % 10;
    let utan_sista = totalt / 10;
    println!("Sista siffran {}, resten {}",
        sista_siffran, utan_sista);
}
