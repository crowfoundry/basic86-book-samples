// MISSIONE: Il parchimetro
// PUNTI: 25
// LIBRO: 31
// OBIETTIVO: Finisci i metodi del Parchimetro: ogni 10 centesimi comprano 6 minuti
// (mai più di 120 sul parchimetro), avanza() fa passare il tempo senza
// scendere sotto zero, scaduto() dice se il tempo è finito. Fai girare
// la mattinata nel main.
// ATTESO:
// Dopo 50 c: 30 min
// 20 min dopo: 10 min
// Dopo 200 c: 120 min
// 100 min dopo: 20 min
// 30 min dopo: 0 min
// Scaduto: true
// Pagato in tutto: 250 c
// FINE
struct Parchimetro {
    minuti: u32,
    pagato: u32,
}

impl Parchimetro {
    fn nuovo() -> Parchimetro {
        Parchimetro { minuti: 0, pagato: 0 }
    }

    fn inserisci(&mut self, centesimi: u32) {
        self.pagato += centesimi;
        // TODO: compra i minuti, al massimo 120 sul parchimetro.
    }

    // TODO: avanza(&mut self, passati), minuti_rimasti(&self), scaduto(&self)
}

fn main() {
    let mut parchimetro = Parchimetro::nuovo();
    parchimetro.inserisci(50);
    // TODO: avanza 20, inserisci 200, avanza 100, avanza 30, stampando dopo ognuno.
    println!("Pagato in tutto: {} c", parchimetro.pagato);
}
