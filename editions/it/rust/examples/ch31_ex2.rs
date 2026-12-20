struct Membro {
    nome: String,
    compiti: Vec<u32>,
}

impl Membro {
    fn nuovo(nome: &str) -> Membro {
        Membro {
            nome: String::from(nome),
            compiti: Vec::new(),
        }
    }

    fn risolvi(&mut self, punti: u32) {
        self.compiti.push(punti);
    }

    fn punti(&self) -> u32 {
        let mut somma = 0;
        for p in &self.compiti {
            somma += *p;
        }
        somma
    }
}

fn main() {
    let mut pia = Membro::nuovo("Pia");
    pia.risolvi(10);
    pia.risolvi(25);
    pia.risolvi(15);
    let risolti = pia.compiti.len();
    let punti = pia.punti();
    println!("{} ha {punti} punti", pia.nome);
    println!("con {risolti} compiti.");
}
