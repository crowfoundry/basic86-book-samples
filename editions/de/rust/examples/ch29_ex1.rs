fn byte_laenge(text: &String) -> usize {
    text.len()
}

fn main() {
    let name = String::from("Option");
    let n = byte_laenge(&name);
    println!("{name} hat {n} Bytes.");
}
