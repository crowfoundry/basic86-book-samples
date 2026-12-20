fn count_bytes(text: &String) -> usize {
    text.len()
}

fn main() {
    let name = String::from("Option");
    let n = count_bytes(&name);
    println!("{name} has {n} bytes.");
}
