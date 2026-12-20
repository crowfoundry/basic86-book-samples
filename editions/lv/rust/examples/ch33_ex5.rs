fn garakais<'a>(a: &'a str, b: &'a str) -> &'a str {
    if a.len() >= b.len() { a } else { b }
}

fn main() {
    let suns = String::from("Opcija");
    let meitene = String::from("Laura");
    let uzvaretajs = garakais(&suns, &meitene);
    println!("Garākais vārds ir {uzvaretajs}.");
}
