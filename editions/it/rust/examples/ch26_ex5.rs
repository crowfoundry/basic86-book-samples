use std::io;

fn main() {
    let mut totale = 0;
    for giorno in 1..=3 {
        let mut riga = String::new();
        io::stdin().read_line(&mut riga).unwrap();
        let biscotti: i32 =
            riga.trim().parse().unwrap();
        println!(
            "Giorno {giorno}: {biscotti} biscotti"
        );
        totale += biscotti;
    }
    println!("Totale: {totale}");
}
