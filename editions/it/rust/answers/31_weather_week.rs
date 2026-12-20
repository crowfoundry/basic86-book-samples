fn main() {
    let temperature = [3, -1, 5, 8, 6, 11, 2];
    let mut piu_freddo = 0;
    let mut piu_caldo = 0;
    let mut somma = 0;
    for i in 0..temperature.len() {
        somma += temperature[i];
        if temperature[i] < temperature[piu_freddo] {
            piu_freddo = i;
        }
        if temperature[i] > temperature[piu_caldo] {
            piu_caldo = i;
        }
    }
    let media = somma / 7;
    println!("Il più freddo: giorno {}, {} °C",
        piu_freddo + 1, temperature[piu_freddo]);
    println!("Il più caldo: giorno {}, {} °C",
        piu_caldo + 1, temperature[piu_caldo]);
    println!("Media: {media} °C");
    print!("Più caldi della media:");
    for i in 0..temperature.len() {
        if temperature[i] > media {
            print!(" giorno {}", i + 1);
        }
    }
    println!();
}
