struct Membro {
    nome: String,
    eta: u32,
}

fn compleanno(membro: &mut Membro) {
    membro.eta += 1;
}

fn main() {
    let mut gus = Membro {
        nome: String::from("Gus"),
        eta: 12,
    };
    compleanno(&mut gus);
    compleanno(&mut gus);
    println!("{} ora ha {} anni.", gus.nome, gus.eta);
}
