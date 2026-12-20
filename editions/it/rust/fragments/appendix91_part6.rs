let b = a;          // String, Vec e struct si spostano:
                    // adesso a è vuota
let b = a.clone();  // una copia vera
// prestito per leggere: guarda(&a)
fn guarda(x: &String) { }
// prestito per cambiare: modifica(&mut n)
fn modifica(x: &mut u32) {
    *x += 1;
}
for x in &lista { } // cammina in prestito;
                    // *x è il valore
fn piu_lungo<'a>(a: &'a str, b: &'a str) -> &'a str { a }
