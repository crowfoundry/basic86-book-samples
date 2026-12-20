fn grida(nome: &str) -> &str {
    let mut gridato = String::from(nome);
    gridato.push('!');
    &gridato
}

fn main() {
    println!("{}", grida("Option"));
}
