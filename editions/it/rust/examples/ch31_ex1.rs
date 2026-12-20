struct Ciotola {
    biscotti: u32,
    capienza: u32,
}

impl Ciotola {
    fn nuova(capienza: u32) -> Ciotola {
        Ciotola { biscotti: 0, capienza }
    }

    fn e_piena(&self) -> bool {
        self.biscotti == self.capienza
    }

    fn aggiungi(&mut self, n: u32) {
        self.biscotti += n;
        if self.biscotti > self.capienza {
            self.biscotti = self.capienza;
        }
    }
}

fn main() {
    let mut ciotola = Ciotola::nuova(5);
    ciotola.aggiungi(3);
    let pieno = ciotola.e_piena();
    println!("{} dentro, piena: {pieno}",
        ciotola.biscotti);
    ciotola.aggiungi(4);
    let pieno = ciotola.e_piena();
    println!("{} dentro, piena: {pieno}",
        ciotola.biscotti);
}
