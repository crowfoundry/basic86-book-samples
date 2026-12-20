struct Membro {
    nome: String,
    eta: u32,
    compiti: u32,
}

fn main() {
    let laura = Membro {
        nome: String::from("Laura"),
        eta: 12,
        compiti: 27,
    };
    println!("{} ha {} anni e ha risolto {} compiti.",
        laura.nome, laura.eta, laura.compiti);
}
