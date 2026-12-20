fn main() {
    let mut liste = String::new();
    liste.push_str("biscuits");
    liste.push_str(", lait");
    liste.push_str(", encore des biscuits");
    println!("Courses : {liste}");
    println!("Ça fait {} octets.", liste.len());
}
