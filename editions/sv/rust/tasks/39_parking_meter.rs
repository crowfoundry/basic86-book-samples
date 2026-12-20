// UPPGIFT: Parkeringsautomaten
// POÄNG: 25
// BOK: 31
// MÅL: Gör klart metoderna i Automat: varje 10 cent köper 6 minuter (aldrig
// mer än 120 på automaten), ticka() låter tiden gå utan att hamna under
// noll, utgangen() säger om tiden är ute. Kör förmiddagen i main.
// FÖRVÄNTAT:
// Efter 50 c: 30 min
// 20 min senare: 10 min
// Efter 200 c: 120 min
// 100 min senare: 20 min
// 30 min senare: 0 min
// Tiden ute: true
// Betalt totalt: 250 c
// SLUT
struct Automat {
    minuter: u32,
    betalt: u32,
}

impl Automat {
    fn ny() -> Automat {
        Automat { minuter: 0, betalt: 0 }
    }

    fn stoppa_in(&mut self, cent: u32) {
        self.betalt += cent;
        // TODO: köp minuter, högst 120 på automaten.
    }

    // TODO: ticka(&mut self, gatt), minuter_kvar(&self), utgangen(&self)
}

fn main() {
    let mut automat = Automat::ny();
    automat.stoppa_in(50);
    // TODO: ticka 20, stoppa in 200, ticka 100, ticka 30, och skriv ut efter varje.
    println!("Betalt totalt: {} c", automat.betalt);
}
