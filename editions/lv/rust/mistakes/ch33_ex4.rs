fn garakais(a: &str, b: &str) -> &str {
    if a.len() >= b.len() { a } else { b }
}

fn main() {
    println!("{}", garakais("Opcija", "Laura"));
}
