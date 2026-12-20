struct Napf {
    kekse: u32,
    groesse: u32,
}

impl Napf {
    fn neu(groesse: u32) -> Napf {
        Napf { kekse: 0, groesse }
    }

    fn ist_voll(&self) -> bool {
        self.kekse == self.groesse
    }

    fn hinzufuegen(&mut self, n: u32) {
        self.kekse += n;
        if self.kekse > self.groesse {
            self.kekse = self.groesse;
        }
    }
}

fn main() {
    let mut napf = Napf::neu(5);
    napf.hinzufuegen(3);
    let voll = napf.ist_voll();
    println!("{} drin, voll: {voll}", napf.kekse);
    napf.hinzufuegen(4);
    let voll = napf.ist_voll();
    println!("{} drin, voll: {voll}", napf.kekse);
}
