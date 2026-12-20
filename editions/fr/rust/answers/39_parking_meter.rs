struct Horodateur {
    minutes: u32,
    paye: u32,
}

impl Horodateur {
    fn nouveau() -> Horodateur {
        Horodateur { minutes: 0, paye: 0 }
    }

    fn inserer(&mut self, centimes: u32) {
        // 10 centimes = 6 minutes ; 2 heures au plus
        self.paye += centimes;
        self.minutes += centimes / 10 * 6;
        if self.minutes > 120 {
            self.minutes = 120;
        }
    }

    fn attendre(&mut self, ecoule: u32) {
        if ecoule >= self.minutes {
            self.minutes = 0;
        } else {
            self.minutes -= ecoule;
        }
    }

    fn minutes_restantes(&self) -> u32 {
        self.minutes
    }

    fn expire(&self) -> bool {
        self.minutes == 0
    }
}

fn main() {
    let mut horodateur = Horodateur::nouveau();
    horodateur.inserer(50);
    println!("Après 50 c : {} min",
        horodateur.minutes);
    horodateur.attendre(20);
    println!("20 min plus tard : {} min",
        horodateur.minutes);
    horodateur.inserer(200);
    println!("Après 200 c : {} min",
        horodateur.minutes);
    horodateur.attendre(100);
    println!("100 min plus tard : {} min",
        horodateur.minutes);
    horodateur.attendre(30);
    let reste = horodateur.minutes_restantes();
    println!("30 min plus tard : {reste} min");
    println!("Expiré : {}", horodateur.expire());
    println!("Payé en tout : {} c", horodateur.paye);
}
