fn main() {
    let temperaturer = [4, 7, 6, 9, 12, 10, 8];
    let mut summa = 0;
    for i in 0..temperaturer.len() {
        summa += temperaturer[i];
    }
    println!("Summa: {summa}");
    println!("Medel: {} grader", summa / 7);
}
