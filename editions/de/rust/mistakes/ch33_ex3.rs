fn rufen(name: &str) -> &str {
    let mut laut = String::from(name);
    laut.push('!');
    &laut
}

fn main() {
    println!("{}", rufen("Option"));
}
