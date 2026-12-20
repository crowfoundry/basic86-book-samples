let b = a;              // un String, Vec o struct se
                        // entrega: ahora a está vacía
let b = a.clone();      // una copia de verdad
fn mirar(x: &String) { } // prestado para leer:
                         // mirar(&a)
fn editar(x: &mut u32) { // prestado para cambiar:
    *x += 1;             // editar(&mut n)
}
for x in &lista { }     // recorrer una lista prestada;
                        // *x es el valor
fn mas_largo<'a>(a: &'a str, b: &'a str) -> &'a str {
    a
}
