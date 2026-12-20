struct Dalibnieks {
    vards: String,
    uzdevumi: Vec<u32>,
}

impl Dalibnieks {
    fn jauns(vards: &str) -> Dalibnieks {
        Dalibnieks {
            vards: String::from(vards),
            uzdevumi: Vec::new(),
        }
    }

    fn atrisinat(&mut self, punkti: u32) {
        self.uzdevumi.push(punkti);
    }

    fn punkti(&self) -> u32 {
        let mut summa = 0;
        for p in &self.uzdevumi {
            summa += *p;
        }
        summa
    }
}

fn main() {
    let mut pija = Dalibnieks::jauns("Pija");
    pija.atrisinat(10);
    pija.atrisinat(25);
    pija.atrisinat(15);
    let atrisinati = pija.uzdevumi.len();
    let punkti = pija.punkti();
    println!("{} savāca {punkti} punktus", pija.vards);
    println!("par {atrisinati} uzdevumiem.");
}
