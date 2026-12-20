fn dienas_nosaukums(n: u32) -> &'static str {
    match n {
        1 => "pirmdiena",
        2 => "otrdiena",
        3 => "trešdiena",
        _ => "kāda cita diena",
    }
}

fn main() {
    println!("Pulciņa diena ir {}.",
        dienas_nosaukums(2));
}
