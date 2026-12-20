fn main() {
    let temperature = 17;
    let il_pleut = true;
    if temperature < 10 {
        println!("Manteau.");
    } else if il_pleut && temperature < 18 {
        println!("Parapluie et un pull.");
    } else if il_pleut {
        println!("Juste le parapluie.");
    } else {
        println!("Vas-y comme ça.");
    }
}
