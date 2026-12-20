fn main() {
    let mut ticket = String::from("Karte für ");
    let name = "Laura";
    ticket.push_str(name);
    let platz = 14;
    println!("{ticket}, Platz {platz}");
    ticket.clear();
    println!("Nach clear: [{ticket}] (leer: {})",
        ticket.is_empty());
}
