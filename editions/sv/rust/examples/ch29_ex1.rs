fn byte_langd(text: &String) -> usize {
    text.len()
}

fn main() {
    let namn = String::from("Option");
    let n = byte_langd(&namn);
    println!("{namn} har {n} byte.");
}
