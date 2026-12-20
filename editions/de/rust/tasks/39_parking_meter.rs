// AUFGABE: Die Parkuhr
// PUNKTE: 25
// BUCH: 31
// ZIEL: Mach die Methoden der Parkuhr fertig: Je 10 Cent kaufen 6 Minuten (nie
// mehr als 120 auf der Uhr), ticken() lässt Zeit vergehen, ohne unter
// null zu fallen, abgelaufen() sagt, ob die Zeit um ist. Spiel in main
// den Vormittag durch.
// ERWARTET:
// Nach 50 c: 30 min
// Nach 20 min: 10 min
// Nach 200 c: 120 min
// Nach 100 min: 20 min
// Nach 30 min: 0 min
// Abgelaufen: true
// Gesamt bezahlt: 250 c
// ENDE
struct Parkuhr {
    minuten: u32,
    bezahlt: u32,
}

impl Parkuhr {
    fn neue() -> Parkuhr {
        Parkuhr { minuten: 0, bezahlt: 0 }
    }

    fn einwerfen(&mut self, cent: u32) {
        self.bezahlt += cent;
        // TODO: Minuten kaufen, höchstens 120 auf der Uhr.
    }

    // TODO: ticken(&mut self, vergangen), restminuten(&self), abgelaufen(&self)
}

fn main() {
    let mut parkuhr = Parkuhr::neue();
    parkuhr.einwerfen(50);
    // TODO: 20 ticken, 200 einwerfen, 100 ticken, 30 ticken, nach jedem Schritt ausgeben.
    println!("Gesamt bezahlt: {} c", parkuhr.bezahlt);
}
