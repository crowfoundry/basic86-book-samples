fn main() {
    let erwachsene = 3;
    let kinder = 5;
    let preis_erwachsene = 120;
    let preis_kinder = 60;
    let vollpreis = erwachsene * preis_erwachsene
        + kinder * preis_kinder;
    let gruppe = (erwachsene + kinder) * 70;
    println!("Einzelfahrscheine: {vollpreis} c");
    println!("Gruppenticket: {gruppe} c");
    println!("Ersparnis: {} c", vollpreis - gruppe);
}
