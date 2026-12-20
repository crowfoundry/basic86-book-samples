// RETO: La tabla de verdad
// PUNTOS: 10
// LIBRO: 14
// OBJETIVO: Imprime la tabla de && y || para cada pareja de true y false, alineada
// como en la salida esperada.
// ESPERADO:
// a     b     y     o
// true  true  true  true
// true  false false  true
// false true  false  true
// false false false  false
// FIN
fn main() {
    let t = true;
    let f = false;
    println!("a     b     y     o");
    println!("{t}  {t}  {}  {}", t && t, t || t);
    // TODO: las otras tres filas.
    println!("{f}", );
}
