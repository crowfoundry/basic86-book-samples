fn main() {
    let mut ticket = String::from("Ticket for ");
    let name = "Laura";
    ticket.push_str(name);
    let seat = 14;
    println!("{ticket}, seat {seat}");
    ticket.clear();
    println!("After clear: [{ticket}] (empty: {})",
        ticket.is_empty());
}
