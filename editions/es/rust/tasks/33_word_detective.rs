// RETO: El detective de palabras
// PUNTOS: 20
// LIBRO: 25
// OBJETIVO: Estudia la frase carácter a carácter: cuenta las letras (no los
// espacios), las vocales (a e i o u, y la O mayúscula) y las palabras, y
// construye un String con la primera letra de cada palabra.
// ESPERADO:
// Texto: Option persigue al cartero los martes
// Letras: 32
// Vocales: 14
// Palabras: 6
// Iniciales: Opaclm
// FIN
fn main() {
    let texto = String::from("Option persigue al cartero los martes");
    let mut letras = 0;
    for c in texto.chars() {
        if c != ' ' {
            letras += 1;
        }
    }
    println!("Texto: {texto}");
    println!("Letras: {letras}");
    // TODO: las vocales, las palabras y el String de iniciales.
}
