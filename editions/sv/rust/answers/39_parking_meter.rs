struct Automat {
    minuter: u32,
    betalt: u32,
}

impl Automat {
    fn ny() -> Automat {
        Automat { minuter: 0, betalt: 0 }
    }

    fn stoppa_in(&mut self, cent: u32) {
        // 10 cent köper 6 minuter; högst 2 timmar
        self.betalt += cent;
        self.minuter += cent / 10 * 6;
        if self.minuter > 120 {
            self.minuter = 120;
        }
    }

    fn ticka(&mut self, gatt: u32) {
        if gatt >= self.minuter {
            self.minuter = 0;
        } else {
            self.minuter -= gatt;
        }
    }

    fn minuter_kvar(&self) -> u32 {
        self.minuter
    }

    fn utgangen(&self) -> bool {
        self.minuter == 0
    }
}

fn main() {
    let mut automat = Automat::ny();
    automat.stoppa_in(50);
    println!("Efter 50 c: {} min", automat.minuter);
    automat.ticka(20);
    println!("20 min senare: {} min", automat.minuter);
    automat.stoppa_in(200);
    println!("Efter 200 c: {} min", automat.minuter);
    automat.ticka(100);
    println!("100 min senare: {} min",
        automat.minuter);
    automat.ticka(30);
    let kvar = automat.minuter_kvar();
    println!("30 min senare: {kvar} min");
    println!("Tiden ute: {}", automat.utgangen());
    println!("Betalt totalt: {} c", automat.betalt);
}
