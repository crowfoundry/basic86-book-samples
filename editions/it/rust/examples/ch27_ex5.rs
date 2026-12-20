struct Membro {
    nome: String,
    eta: u32,
    compiti: u32,
}

fn compleanno(membro: Membro) -> Membro {
    let mut scheda = membro;
    scheda.eta += 1;
    scheda
}

fn main() {
    let gus = Membro {
        nome: String::from("Gus"),
        eta: 12,
        compiti: 9,
    };
    let gus = compleanno(gus);
    print!("Buon compleanno, {}! ", gus.nome);
    println!("Ora ha {} anni e {} compiti risolti.",
        gus.eta, gus.compiti);
}
