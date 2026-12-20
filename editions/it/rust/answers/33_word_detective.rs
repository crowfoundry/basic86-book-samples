fn main() {
    let testo = String::from(
        "Option rincorre il postino ogni sabato",
    );
    let mut lettere = 0;
    let mut vocali = 0;
    let mut parole = 0;
    let mut iniziali = String::new();
    let mut parola_nuova = true;
    for c in testo.chars() {
        if c == ' ' {
            parola_nuova = true;
        } else {
            lettere += 1;
            if c == 'a' || c == 'e' || c == 'i'
                || c == 'o' || c == 'u' || c == 'O'
            {
                vocali += 1;
            }
            if parola_nuova {
                parole += 1;
                iniziali.push(c);
                parola_nuova = false;
            }
        }
    }
    println!("Testo: {testo}");
    println!("Lettere: {lettere}");
    println!("Vocali: {vocali}");
    println!("Parole: {parole}");
    println!("Iniziali: {iniziali}");
}
