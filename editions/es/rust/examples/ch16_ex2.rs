fn main() {
    let temperatura = 17;
    let llueve = true;
    if temperatura < 10 {
        println!("Abrigo.");
    } else if llueve && temperatura < 18 {
        println!("Paraguas y jersey.");
    } else if llueve {
        println!("Solo el paraguas.");
    } else {
        println!("Sal tal cual.");
    }
}
