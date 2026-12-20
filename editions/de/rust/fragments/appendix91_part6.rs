let b = a;              // String, Vec oder Struktur:
                        // weggegeben, a ist jetzt leer
let b = a.clone();      // eine echte Kopie
fn anschauen(x: &String) { }
                        // zum Lesen: anschauen(&a)
fn aendern(x: &mut u32) {
    *x += 1;            // zum Ändern: aendern(&mut n)
}
for x in &liste { }     // Liste ausleihen und
                        // durchlaufen; *x ist der Wert
fn laenger<'a>(a: &'a str, b: &'a str) -> &'a str { a }
