struct Membro {
    nome: String,
    eta: u32,
    compiti: u32,
}

fn main() {
    let mut oskar = Membro {
        nome: String::from("Oskar"),
        eta: 12,
        compiti: 25,
    };
    oskar.compiti += 3;
    oskar.nome.push_str(" Rugginetti");
    println!("{}: {} compiti",
        oskar.nome, oskar.compiti);
}
