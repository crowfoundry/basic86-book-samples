fn main() {
    let piove = true;
    let ventoso = false;
    let temperatura = 6;
    let option_sveglio = true;
    if !option_sveglio {
        println!("Lascialo dormire.");
    } else if piove && ventoso {
        println!("Giretto breve intorno all'isolato.");
    } else if piove || temperatura < 5 {
        println!(
            "Passeggiata con ombrello e cappotto."
        );
    } else {
        println!("Passeggiata lunga fino al parco.");
    }
    let bella_giornata =
        !piove && !ventoso && temperatura >= 10;
    println!(
        "Giornata da spiaggia: {bella_giornata}"
    );
}
