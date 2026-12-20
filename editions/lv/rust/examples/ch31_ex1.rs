struct Bloda {
    cepumi: u32,
    izmers: u32,
}

impl Bloda {
    fn jauna(izmers: u32) -> Bloda {
        Bloda { cepumi: 0, izmers }
    }

    fn ir_pilna(&self) -> bool {
        self.cepumi == self.izmers
    }

    fn pievienot(&mut self, n: u32) {
        self.cepumi += n;
        if self.cepumi > self.izmers {
            self.cepumi = self.izmers;
        }
    }
}

fn main() {
    let mut bloda = Bloda::jauna(5);
    bloda.pievienot(3);
    let pilns = bloda.ir_pilna();
    println!("{} iekšā, pilna: {pilns}", bloda.cepumi);
    bloda.pievienot(4);
    let pilns = bloda.ir_pilna();
    println!("{} iekšā, pilna: {pilns}", bloda.cepumi);
}
