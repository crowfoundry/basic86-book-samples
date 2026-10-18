fn main() {
    let mut list = String::new();
    list.push_str("biscuits");
    list.push_str(", milk");
    list.push_str(", more biscuits");
    println!("Shopping: {list}");
    println!("That is {} letters long.", list.len());
}
