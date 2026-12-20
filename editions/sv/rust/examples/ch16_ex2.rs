fn main() {
    let temperatur = 17;
    let regnar = true;
    if temperatur < 10 {
        println!("Jacka.");
    } else if regnar && temperatur < 18 {
        println!("Paraply och tröja.");
    } else if regnar {
        println!("Bara paraplyet.");
    } else {
        println!("Gå bara.");
    }
}
