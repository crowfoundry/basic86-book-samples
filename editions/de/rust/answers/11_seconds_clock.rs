fn main() {
    let gesamt = 100000;
    let tage = gesamt / 86400;
    let stunden = gesamt % 86400 / 3600;
    let minuten = gesamt % 3600 / 60;
    let sekunden = gesamt % 60;
    println!("{gesamt} Sekunden sind");
    println!(
        "Tage: {}, Std.: {}, Min.: {}, Sek.: {}",
        tage, stunden, minuten, sekunden
    );
}
