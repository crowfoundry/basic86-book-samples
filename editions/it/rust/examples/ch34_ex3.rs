fn main() {
    let mut totale = 0;
    for giorno in 1..=3 {
        let mangiati = giorno * 2;
        totale += mangiati;
        println!(
            "giorno {}: mangiati {}, totale {}",
            giorno, mangiati, totale
        );
    }
}
