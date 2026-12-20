fn crier(nom: &str) -> &str {
    let mut fort = String::from(nom);
    fort.push('!');
    &fort
}

fn main() {
    println!("{}", crier("Option"));
}
