struct Bol {
    biscuits: u32,
    taille: u32,
}

impl Bol {
    fn nouveau(taille: u32) -> Bol {
        Bol { biscuits: 0, taille }
    }

    fn est_plein(&self) -> bool {
        self.biscuits == self.taille
    }

    fn ajouter(&mut self, n: u32) {
        self.biscuits += n;
        if self.biscuits > self.taille {
            self.biscuits = self.taille;
        }
    }
}

fn main() {
    let mut bol = Bol::nouveau(5);
    bol.ajouter(3);
    let plein = bol.est_plein();
    println!("{} dedans, plein : {plein}",
        bol.biscuits);
    bol.ajouter(4);
    let plein = bol.est_plein();
    println!("{} dedans, plein : {plein}",
        bol.biscuits);
}
