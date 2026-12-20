fn piu_lungo(a: &str, b: &str) -> &str {
    if a.len() >= b.len() { a } else { b }
}

fn main() {
    println!("{}", piu_lungo("Option", "Laura"));
}
