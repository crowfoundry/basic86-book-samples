// DÉFI: L'horodateur
// POINTS: 25
// LIVRE: 31
// BUT: Termine les méthodes d'Horodateur : chaque 10 centimes achète 6
// minutes (jamais plus de 120 sur l'horodateur), attendre() fait passer
// le temps sans descendre sous zéro, expire() dit si le temps est
// écoulé. Fais tourner la matinée dans main.
// ATTENDU:
// Après 50 c : 30 min
// 20 min plus tard : 10 min
// Après 200 c : 120 min
// 100 min plus tard : 20 min
// 30 min plus tard : 0 min
// Expiré : true
// Payé en tout : 250 c
// FIN
struct Horodateur {
    minutes: u32,
    paye: u32,
}

impl Horodateur {
    fn nouveau() -> Horodateur {
        Horodateur { minutes: 0, paye: 0 }
    }

    fn inserer(&mut self, centimes: u32) {
        self.paye += centimes;
        // TODO: achète des minutes, 120 au plus sur l'horodateur.
    }

    // TODO: attendre(&mut self, ecoule), minutes_restantes(&self), expire(&self)
}

fn main() {
    let mut horodateur = Horodateur::nouveau();
    horodateur.inserer(50);
    // TODO: attends 20, insère 200, attends 100, attends 30, en affichant après chaque fois.
    println!("Payé en tout : {} c", horodateur.paye);
}
