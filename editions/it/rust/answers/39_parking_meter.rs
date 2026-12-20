struct Parchimetro {
    minuti: u32,
    pagato: u32,
}

impl Parchimetro {
    fn nuovo() -> Parchimetro {
        Parchimetro { minuti: 0, pagato: 0 }
    }

    fn inserisci(&mut self, centesimi: u32) {
        // 10 centesimi = 6 minuti; al massimo 2 ore
        self.pagato += centesimi;
        self.minuti += centesimi / 10 * 6;
        if self.minuti > 120 {
            self.minuti = 120;
        }
    }

    fn avanza(&mut self, passati: u32) {
        if passati >= self.minuti {
            self.minuti = 0;
        } else {
            self.minuti -= passati;
        }
    }

    fn minuti_rimasti(&self) -> u32 {
        self.minuti
    }

    fn scaduto(&self) -> bool {
        self.minuti == 0
    }
}

fn main() {
    let mut parchimetro = Parchimetro::nuovo();
    parchimetro.inserisci(50);
    println!("Dopo 50 c: {} min",
        parchimetro.minuti);
    parchimetro.avanza(20);
    println!("20 min dopo: {} min",
        parchimetro.minuti);
    parchimetro.inserisci(200);
    println!("Dopo 200 c: {} min",
        parchimetro.minuti);
    parchimetro.avanza(100);
    println!("100 min dopo: {} min",
        parchimetro.minuti);
    parchimetro.avanza(30);
    let rimasti = parchimetro.minuti_rimasti();
    println!("30 min dopo: {rimasti} min");
    println!("Scaduto: {}", parchimetro.scaduto());
    println!("Pagato in tutto: {} c",
        parchimetro.pagato);
}
