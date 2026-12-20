fn finde(liste: &Vec<u32>, n: u32) -> Option<usize> {
    for i in 0..liste.len() {
        if liste[i] == n {
            return Some(i);
        }
    }
    None
}

fn main() {
    let spinde: Vec<u32> = vec![14, 9, 27];
    if let Some(i) = finde(&spinde, 27) {
        println!("27 gefunden, an Stelle {i}.");
    } else {
        println!("Keine 27.");
    }
    let fuenf = finde(&spinde, 5).unwrap_or(99);
    println!("Stelle von 5, sonst 99: {fuenf}");
}
