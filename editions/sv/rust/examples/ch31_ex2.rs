struct Medlem {
    namn: String,
    uppgifter: Vec<u32>,
}

impl Medlem {
    fn ny(namn: &str) -> Medlem {
        Medlem {
            namn: String::from(namn),
            uppgifter: Vec::new(),
        }
    }

    fn los_uppgift(&mut self, poang: u32) {
        self.uppgifter.push(poang);
    }

    fn poang(&self) -> u32 {
        let mut summa = 0;
        for p in &self.uppgifter {
            summa += *p;
        }
        summa
    }
}

fn main() {
    let mut pia = Medlem::ny("Pia");
    pia.los_uppgift(10);
    pia.los_uppgift(25);
    pia.los_uppgift(15);
    let losta = pia.uppgifter.len();
    let poang = pia.poang();
    println!("{} har {poang} poäng", pia.namn);
    println!("från {losta} uppgifter.");
}
