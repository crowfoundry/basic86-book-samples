struct Membro {
    nome: String,
    compiti: u32,
}

fn descrivi(membro: &Membro) {
    println!("{} ha risolto {} compiti.",
        membro.nome, membro.compiti);
}

fn main() {
    let lina = Membro {
        nome: String::from("Lina"),
        compiti: 31,
    };
    descrivi(&lina);
    descrivi(&lina);
    println!("La scheda è ancora nella scatola: {}",
        lina.nome);
}
