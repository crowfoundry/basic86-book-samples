fn main() {
    let total = 100000;
    let jours = total / 86400;
    let heures = total % 86400 / 3600;
    let minutes = total % 3600 / 60;
    let secondes = total % 60;
    println!("{total} secondes, c'est");
    print!("Jours : {jours}, heures : {heures}, ");
    println!(
        "minutes : {minutes}, secondes : {secondes}"
    );
}
