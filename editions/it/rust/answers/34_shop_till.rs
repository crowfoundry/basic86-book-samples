use std::io;

fn main() {
    let mut riga = String::new();
    io::stdin().read_line(&mut riga).unwrap();
    let conta: u32 = riga.trim().parse().unwrap();
    let mut totale = 0;
    let mut piu_caro = 0;
    for articolo in 1..=conta {
        let mut riga_prezzi = String::new();
        io::stdin()
            .read_line(&mut riga_prezzi)
            .unwrap();
        let prezzo: u32 =
            riga_prezzi.trim().parse().unwrap();
        println!("Articolo {articolo}: {prezzo} c");
        totale += prezzo;
        if prezzo > piu_caro {
            piu_caro = prezzo;
        }
    }
    println!("Totale: {totale} c");
    println!("Il più caro: {piu_caro} c");
    println!("Media: {} c", totale / conta);
}
