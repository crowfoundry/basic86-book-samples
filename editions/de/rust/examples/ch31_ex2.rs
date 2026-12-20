struct Mitglied {
    name: String,
    aufgaben: Vec<u32>,
}

impl Mitglied {
    fn neues(name: &str) -> Mitglied {
        Mitglied {
            name: String::from(name),
            aufgaben: Vec::new(),
        }
    }

    fn loesen(&mut self, punkte: u32) {
        self.aufgaben.push(punkte);
    }

    fn punkte(&self) -> u32 {
        let mut summe = 0;
        for p in &self.aufgaben {
            summe += *p;
        }
        summe
    }
}

fn main() {
    let mut pia = Mitglied::neues("Pia");
    pia.loesen(10);
    pia.loesen(25);
    pia.loesen(15);
    let geloest = pia.aufgaben.len();
    let punkte = pia.punkte();
    println!("{} hat {punkte} Punkte", pia.name);
    println!("aus {geloest} Aufgaben.");
}
