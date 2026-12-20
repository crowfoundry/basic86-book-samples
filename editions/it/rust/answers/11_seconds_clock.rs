fn main() {
    let totale = 100000;
    let giorni = totale / 86400;
    let ore = totale % 86400 / 3600;
    let minuti = totale % 3600 / 60;
    let secondi = totale % 60;
    println!("{totale} secondi sono:");
    println!(
        "giorni {}, ore {}, minuti {}, secondi {}",
        giorni, ore, minuti, secondi
    );
}
