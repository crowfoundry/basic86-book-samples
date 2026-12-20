fn main() {
    let mut bilete = String::from("Biļete: ");
    let vards = "Laura";
    bilete.push_str(vards);
    let vieta = 14;
    println!("{bilete}, vieta {vieta}");
    bilete.clear();
    println!("Pēc clear: [{bilete}] (tukšs: {})",
        bilete.is_empty());
}
