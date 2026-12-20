struct Parkuhr {
    minuten: u32,
    bezahlt: u32,
}

impl Parkuhr {
    fn neue() -> Parkuhr {
        Parkuhr { minuten: 0, bezahlt: 0 }
    }

    fn einwerfen(&mut self, cent: u32) {
        // 10 Cent = 6 Minuten; höchstens 2 Stunden
        self.bezahlt += cent;
        self.minuten += cent / 10 * 6;
        if self.minuten > 120 {
            self.minuten = 120;
        }
    }

    fn ticken(&mut self, vergangen: u32) {
        if vergangen >= self.minuten {
            self.minuten = 0;
        } else {
            self.minuten -= vergangen;
        }
    }

    fn restminuten(&self) -> u32 {
        self.minuten
    }

    fn abgelaufen(&self) -> bool {
        self.minuten == 0
    }
}

fn main() {
    let mut parkuhr = Parkuhr::neue();
    parkuhr.einwerfen(50);
    println!("Nach 50 c: {} min", parkuhr.minuten);
    parkuhr.ticken(20);
    println!("Nach 20 min: {} min", parkuhr.minuten);
    parkuhr.einwerfen(200);
    println!("Nach 200 c: {} min", parkuhr.minuten);
    parkuhr.ticken(100);
    println!("Nach 100 min: {} min", parkuhr.minuten);
    parkuhr.ticken(30);
    let uebrig = parkuhr.restminuten();
    println!("Nach 30 min: {uebrig} min");
    println!("Abgelaufen: {}", parkuhr.abgelaufen());
    println!("Gesamt bezahlt: {} c", parkuhr.bezahlt);
}
