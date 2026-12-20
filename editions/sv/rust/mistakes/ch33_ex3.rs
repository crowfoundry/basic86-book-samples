fn ropa(namn: &str) -> &str {
    let mut hogljudd = String::from(namn);
    hogljudd.push('!');
    &hogljudd
}

fn main() {
    println!("{}", ropa("Option"));
}
