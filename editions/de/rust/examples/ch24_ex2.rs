fn main() {
    let temperaturen = [4, 7, 6, 9, 12, 10, 8];
    let mut summe = 0;
    for i in 0..temperaturen.len() {
        summe += temperaturen[i];
    }
    println!("Summe: {summe}");
    println!("Durchschnitt: {} Grad", summe / 7);
}
