// UZDEVUMS: Stāvvietas automāts
// PUNKTI: 25
// GRĀMATA: 31
// MĒRĶIS: Pabeidz tipa Automats metodes: katri 10 centi nopērk 6 minūtes
// (automātā nekad ne vairāk par 120), tiksket() ļauj laikam paiet, bet
// minūtes nenoslīd zem nulles, ir_beidzies() pasaka, vai laiks beidzies.
// Izspēlē rītu funkcijā main.
// SAGAIDĀMS:
// Pēc 50 c: 30 min
// 20 min vēlāk: 10 min
// Pēc 200 c: 120 min
// 100 min vēlāk: 20 min
// 30 min vēlāk: 0 min
// Laiks beidzies: true
// Kopā samaksāts: 250 c
// BEIGAS
struct Automats {
    minutes: u32,
    samaksats: u32,
}

impl Automats {
    fn jauns() -> Automats {
        Automats { minutes: 0, samaksats: 0 }
    }

    fn iemest(&mut self, centi: u32) {
        self.samaksats += centi;
        // TODO: nopērc minūtes, automātā ne vairāk par 120.
    }

    // TODO: tiksket(&mut self, pagajis), atlikusas_minutes(&self), ir_beidzies(&self)
}

fn main() {
    let mut automats = Automats::jauns();
    automats.iemest(50);
    // TODO: tiksket 20, iemest 200, tiksket 100, tiksket 30, un izvadi pēc katra.
    println!("Kopā samaksāts: {} c", automats.samaksats);
}
