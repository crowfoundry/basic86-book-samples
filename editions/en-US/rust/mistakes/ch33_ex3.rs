fn shout(name: &str) -> &str {
    let mut loud = String::from(name);
    loud.push('!');
    &loud
}

fn main() {
    println!("{}", shout("Option"));
}
