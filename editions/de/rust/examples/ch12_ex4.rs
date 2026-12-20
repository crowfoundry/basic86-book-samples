fn main() {
    let gesamt = 754;
    let minuten = gesamt / 60;
    let sekunden = gesamt % 60;
    println!("{} Sekunden = {} min {} s",
        gesamt, minuten, sekunden);
    let letzte_ziffer = gesamt % 10;
    let ohne_letzte = gesamt / 10;
    println!("Letzte Ziffer {}, der Rest {}",
        letzte_ziffer, ohne_letzte);
}
