fn main() {
    let texto = String::from(
        "Option persigue al cartero los martes",
    );
    let mut letras = 0;
    let mut vocales = 0;
    let mut palabras = 0;
    let mut iniciales = String::new();
    let mut palabra_nueva = true;
    for c in texto.chars() {
        if c == ' ' {
            palabra_nueva = true;
        } else {
            letras += 1;
            if c == 'a' || c == 'e' || c == 'i'
                || c == 'o' || c == 'u' || c == 'O'
            {
                vocales += 1;
            }
            if palabra_nueva {
                palabras += 1;
                iniciales.push(c);
                palabra_nueva = false;
            }
        }
    }
    println!("Texto: {texto}");
    println!("Letras: {letras}");
    println!("Vocales: {vocales}");
    println!("Palabras: {palabras}");
    println!("Iniciales: {iniciales}");
}
