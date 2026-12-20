fn main() {
    let temperature = [4, 7, 6, 9, 12, 10, 8];
    let mut somma = 0;
    for i in 0..temperature.len() {
        somma += temperature[i];
    }
    println!("Somma: {somma}");
    println!("Media: {} gradi", somma / 7);
}
