use std::io;

fn main() {
    println!("Quanti anni ha il cane?");
    let mut eta = String::new();
    io::stdin().read_line(&mut eta).unwrap();
    let eta: u32 = eta.trim().parse().unwrap();
    println!("L'anno prossimo ne avrà {}.", eta + 1);
}
