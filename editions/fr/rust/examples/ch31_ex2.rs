struct Membre {
    nom: String,
    taches: Vec<u32>,
}

impl Membre {
    fn nouveau(nom: &str) -> Membre {
        Membre {
            nom: String::from(nom),
            taches: Vec::new(),
        }
    }

    fn resoudre(&mut self, points: u32) {
        self.taches.push(points);
    }

    fn points(&self) -> u32 {
        let mut somme = 0;
        for p in &self.taches {
            somme += *p;
        }
        somme
    }
}

fn main() {
    let mut pia = Membre::nouveau("Pia");
    pia.resoudre(10);
    pia.resoudre(25);
    pia.resoudre(15);
    let resolus = pia.taches.len();
    let points = pia.points();
    println!("{} a {points} points", pia.nom);
    println!("grâce à {resolus} tâches.");
}
