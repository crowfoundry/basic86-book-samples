fn main() {
    let temperatures = [3, -1, 5, 8, 6, 11, 2];
    let mut le_plus_froid = 0;
    let mut le_plus_chaud = 0;
    let mut somme = 0;
    for i in 0..temperatures.len() {
        let t = temperatures[i];
        somme += t;
        if t < temperatures[le_plus_froid] {
            le_plus_froid = i;
        }
        if t > temperatures[le_plus_chaud] {
            le_plus_chaud = i;
        }
    }
    let moyenne = somme / 7;
    println!(
        "Le plus froid : jour {} avec {} °C",
        le_plus_froid + 1,
        temperatures[le_plus_froid]
    );
    println!(
        "Le plus chaud : jour {} avec {} °C",
        le_plus_chaud + 1,
        temperatures[le_plus_chaud]
    );
    println!("Moyenne : {moyenne} °C");
    print!("Plus chaud que la moyenne :");
    for i in 0..temperatures.len() {
        if temperatures[i] > moyenne {
            print!(" jour {}", i + 1);
        }
    }
    println!();
}
