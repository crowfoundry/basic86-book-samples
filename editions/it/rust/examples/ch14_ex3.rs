fn main() {
    let piove = false;
    let sveglio = true;
    let passeggiata = !piove && sveglio;
    println!("Passeggiata: {passeggiata}");
    let almeno_uno = piove || sveglio;
    println!("Piove o è sveglio: {almeno_uno}");
}
