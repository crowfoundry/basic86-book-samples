fn main() {
    let temperatures = [4, 7, 6, 9, 12, 10, 8];
    let mut somme = 0;
    for i in 0..temperatures.len() {
        somme += temperatures[i];
    }
    println!("Somme : {somme}");
    println!("Moyenne : {} degrés", somme / 7);
}
