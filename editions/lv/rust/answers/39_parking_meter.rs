struct Automats {
    minutes: u32,
    samaksats: u32,
}

impl Automats {
    fn jauns() -> Automats {
        Automats { minutes: 0, samaksats: 0 }
    }

    fn iemest(&mut self, centi: u32) {
        // 10 c = 6 minūtes, ne vairāk par 2 stundām
        self.samaksats += centi;
        self.minutes += centi / 10 * 6;
        if self.minutes > 120 {
            self.minutes = 120;
        }
    }

    fn tiksket(&mut self, pagajis: u32) {
        if pagajis >= self.minutes {
            self.minutes = 0;
        } else {
            self.minutes -= pagajis;
        }
    }

    fn atlikusas_minutes(&self) -> u32 {
        self.minutes
    }

    fn ir_beidzies(&self) -> bool {
        self.minutes == 0
    }
}

fn main() {
    let mut automats = Automats::jauns();
    automats.iemest(50);
    println!("Pēc 50 c: {} min", automats.minutes);
    automats.tiksket(20);
    println!("20 min vēlāk: {} min", automats.minutes);
    automats.iemest(200);
    println!("Pēc 200 c: {} min", automats.minutes);
    automats.tiksket(100);
    println!(
        "100 min vēlāk: {} min",
        automats.minutes,
    );
    automats.tiksket(30);
    let atlicis = automats.atlikusas_minutes();
    println!("30 min vēlāk: {atlicis} min");
    println!(
        "Laiks beidzies: {}",
        automats.ir_beidzies(),
    );
    println!(
        "Kopā samaksāts: {} c",
        automats.samaksats,
    );
}
